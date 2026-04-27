# DT Fellowship Assignment: Daily Reflection Tree

This repository contains:
- **Part A (mandatory):** deterministic reflection tree as data
- **Part B (bonus):** runnable CLI agent that loads the tree and walks it with zero LLM runtime calls

## Structure

```text
/tree/
  reflection-tree.json
  tree-diagram.md
/agent/
  run_agent.py
/transcripts/
  persona-1-transcript.md
  persona-2-transcript.md
write-up.md
README.md
```

## Part A Deliverables

- Tree data: `tree/reflection-tree.json`
- Visual diagram: `tree/tree-diagram.md` (Mermaid)
- Rationale write-up: `write-up.md`

The tree includes:
- 35 total nodes
- 11 question nodes (fixed options, 3-5 each)
- 6 decision nodes
- 9 reflection nodes
- 6 bridge nodes
- 1 summary node
- Full Axis sequence: Locus -> Orientation -> Radius

## Part B (Optional Bonus): Run the Agent

### Requirements
- Python 3.9+

### Run

From repository root:

```bash
python agent/run_agent.py
```

Optional transcript export:

```bash
python agent/run_agent.py --save-transcript transcripts/my-run.txt
```

## Determinism and Guardrails

- No API calls at runtime.
- No free text input (question nodes are fixed-option only).
- Every option has explicit next-node routing.
- Decision logic uses transparent rules:
  - Answer-based routing
  - Dominant-axis routing from explicit signal tallies
- Reflection/summary text uses static templates with interpolation placeholders only.

## Notes

- The CLI pauses on reflection and summary nodes for user acknowledgment.
- The same answers always produce the same path and same summary.
