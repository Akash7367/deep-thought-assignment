# Daily Reflection Tree Diagram

```mermaid
flowchart TD
    START([START]) --> A1_OPEN{A1_OPEN}
    A1_OPEN --> A1_D1[[A1_D1]]
    A1_D1 -->|Productive/Mixed| A1_QH{A1_Q_AGENCY_HIGH}
    A1_D1 -->|Tough/Frustrating| A1_QL{A1_Q_AGENCY_LOW}
    A1_QH --> A1_QCH{A1_Q_CONTROL_HIGH}
    A1_QL --> A1_QCL{A1_Q_CONTROL_LOW}
    A1_QCH --> A1_D2[[A1_D2]]
    A1_QCL --> A1_D2
    A1_D2 --> A1_RI[A1_R_INTERNAL]
    A1_D2 --> A1_RE[A1_R_EXTERNAL]
    A1_D2 --> A1_RB[A1_R_BALANCED]
    A1_RI --> B12[Bridge 1->2]
    A1_RE --> B12
    A1_RB --> B12

    B12 --> A2_OPEN{A2_OPEN}
    A2_OPEN --> A2_D1[[A2_D1]]
    A2_D1 -->|Giving signals| A2_QG{A2_Q_GIVE}
    A2_D1 -->|Expectation signals| A2_QE{A2_Q_EXPECT}
    A2_QG --> A2_D2[[A2_D2]]
    A2_QE --> A2_D2
    A2_D2 --> A2_RC[A2_R_CONTRIB]
    A2_D2 --> A2_REN[A2_R_ENTITLE]
    A2_D2 --> A2_RB[A2_R_BALANCED]
    A2_RC --> B23[Bridge 2->3]
    A2_REN --> B23
    A2_RB --> B23

    B23 --> A3_OPEN{A3_OPEN}
    A3_OPEN --> A3_D1[[A3_D1]]
    A3_D1 -->|Only me| A3_QN{A3_Q_NARROW}
    A3_D1 -->|Team/Colleague/Customer| A3_QW{A3_Q_WIDE}
    A3_QN --> A3_D2[[A3_D2]]
    A3_QW --> A3_D2
    A3_D2 --> A3_RW[A3_R_WIDE]
    A3_D2 --> A3_RN[A3_R_NARROW]
    A3_D2 --> A3_RB[A3_R_BALANCED]
    A3_RW --> SUMMARY[[SUMMARY]]
    A3_RN --> SUMMARY
    A3_RB --> SUMMARY
    SUMMARY --> END([END])
```

Legend:
- Curly nodes `{}` are `question` nodes.
- Double-square nodes `[[ ]]` are `decision` nodes.
- Rectangles are `reflection` or `bridge` nodes.
