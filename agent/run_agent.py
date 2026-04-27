import argparse
import json
from pathlib import Path
from typing import Any, Dict, List, Optional


def load_tree(tree_path: Path) -> Dict[str, Any]:
    with tree_path.open("r", encoding="utf-8") as f:
        data = json.load(f)
    if "startNodeId" not in data or "nodes" not in data:
        raise ValueError("Invalid tree format: missing startNodeId or nodes")
    return data


def compute_dominant(axis_counts: Dict[str, int], positive: str, negative: str) -> str:
    pos = axis_counts.get(positive, 0)
    neg = axis_counts.get(negative, 0)
    if pos > neg:
        return positive
    if neg > pos:
        return negative
    return "balanced"


def get_dominants(state: Dict[str, Any]) -> Dict[str, str]:
    return {
        "axis1": compute_dominant(state["signals"]["axis1"], "internal", "external"),
        "axis2": compute_dominant(state["signals"]["axis2"], "contribution", "entitlement"),
        "axis3": compute_dominant(state["signals"]["axis3"], "other", "self"),
    }


def interpolate(text: str, state: Dict[str, Any]) -> str:
    dominants = get_dominants(state)
    out = text

    answer_tokens = [
        "{answers.A1_OPEN}",
        "{answers.A2_OPEN}",
        "{answers.A3_OPEN}",
        "{answers.A1_Q_AGENCY_HIGH}",
        "{answers.A1_Q_AGENCY_LOW}",
        "{answers.A2_Q_GIVE}",
        "{answers.A2_Q_EXPECT}",
        "{answers.A3_Q_WIDE}",
        "{answers.A3_Q_NARROW}",
    ]
    for token in answer_tokens:
        node_id = token[len("{answers.") : -1]
        out = out.replace(token, state["answers"].get(node_id, ""))

    out = out.replace("{axis1.dominant}", dominants["axis1"])
    out = out.replace("{axis2.dominant}", dominants["axis2"])
    out = out.replace("{axis3.dominant}", dominants["axis3"])
    return out


def apply_signal(signal: Optional[str], state: Dict[str, Any]) -> None:
    if not signal:
        return
    if ":" not in signal:
        return
    axis, pole = signal.split(":", 1)
    if axis in state["signals"]:
        state["signals"][axis][pole] = state["signals"][axis].get(pole, 0) + 1


def route_decision(node: Dict[str, Any], state: Dict[str, Any]) -> str:
    rules: List[Dict[str, Any]] = node.get("rules", [])
    dominants = get_dominants(state)

    for rule in rules:
        condition = rule.get("if", {})
        target = rule.get("goto")
        if not target:
            continue

        if "answerNodeId" in condition and "includes" in condition:
            answer = state["answers"].get(condition["answerNodeId"])
            if answer in condition["includes"]:
                return target

        if "dominantEquals" in condition:
            axis = condition["dominantEquals"].get("axis")
            value = condition["dominantEquals"].get("value")
            if axis and value and dominants.get(axis) == value:
                return target

    default_next = node.get("defaultNext")
    if not default_next:
        raise ValueError(f"Decision node {node['id']} has no matched rule and no defaultNext")
    return default_next


def choose_option(options: List[Dict[str, Any]]) -> Dict[str, Any]:
    while True:
        choice = input("Select option number: ").strip()
        if not choice.isdigit():
            print("Please enter a valid number.")
            continue
        idx = int(choice)
        if 1 <= idx <= len(options):
            return options[idx - 1]
        print("Choice out of range.")


def run(tree: Dict[str, Any], transcript_path: Optional[Path]) -> None:
    nodes_by_id = {node["id"]: node for node in tree["nodes"]}
    current = tree["startNodeId"]
    state: Dict[str, Any] = {
        "answers": {},
        "signals": {
            "axis1": {"internal": 0, "external": 0},
            "axis2": {"contribution": 0, "entitlement": 0},
            "axis3": {"other": 0, "self": 0},
        },
    }

    transcript: List[str] = []

    while True:
        if current not in nodes_by_id:
            raise ValueError(f"Unknown node id: {current}")
        node = nodes_by_id[current]
        ntype = node["type"]
        text = interpolate(node.get("text", ""), state)

        transcript.append(f"[{ntype.upper()}] {node['id']}: {text}")
        print(f"\n{text}")

        if ntype == "end":
            break

        if ntype == "question":
            options = node.get("options", [])
            if not options:
                raise ValueError(f"Question node {node['id']} has no options")
            for i, option in enumerate(options, start=1):
                print(f"  {i}. {option['label']}")
            selected = choose_option(options)
            label = selected["label"]
            state["answers"][node["id"]] = label
            apply_signal(selected.get("signal"), state)
            transcript.append(f"  -> ANSWER: {label}")
            current = selected["next"]
            continue

        if ntype == "decision":
            current = route_decision(node, state)
            transcript.append(f"  -> ROUTE TO: {current}")
            continue

        if ntype in {"start", "bridge"}:
            next_id = node.get("next")
            if not next_id:
                raise ValueError(f"Node {node['id']} missing next")
            current = next_id
            continue

        if ntype in {"reflection", "summary"}:
            input("Press Enter to continue...")
            next_id = node.get("next")
            if not next_id:
                raise ValueError(f"Node {node['id']} missing next")
            current = next_id
            continue

        raise ValueError(f"Unsupported node type: {ntype}")

    if transcript_path:
        transcript_path.parent.mkdir(parents=True, exist_ok=True)
        transcript_path.write_text("\n".join(transcript), encoding="utf-8")
        print(f"\nTranscript saved to {transcript_path}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Run deterministic daily reflection tree.")
    default_tree = Path(__file__).resolve().parents[1] / "tree" / "reflection-tree.json"
    parser.add_argument(
        "--tree",
        type=Path,
        default=default_tree,
        help="Path to reflection tree JSON file",
    )
    parser.add_argument(
        "--save-transcript",
        type=Path,
        default=None,
        help="Optional path to save session transcript",
    )
    args = parser.parse_args()

    tree = load_tree(args.tree)
    run(tree, args.save_transcript)


if __name__ == "__main__":
    main()
