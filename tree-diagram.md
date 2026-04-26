# Daily Reflection Tree — Visual Diagram

```mermaid
flowchart TD
    START([🌙 START\nOpening greeting]) --> A1_OPEN

    subgraph AXIS1 ["AXIS 1 — LOCUS: Victim vs Victor"]
        A1_OPEN[Q: Weather report for today?\nSunny / Cloudy / Stormy / Calm after storm]
        A1_D1{Decision:\nPositive or Negative day?}
        A1_Q_HIGH[Q: When things went well,\nwhat was the main reason?]
        A1_Q_LOW[Q: When things got difficult,\nwhat was your first instinct?]
        A1_D2_HIGH{Decision:\nSelf-driven or External?}
        A1_D2_LOW{Decision:\nInternal or External instinct?}
        A1_Q2_INTERNAL[Q: Describe one deliberate\nchoice you made today]
        A1_Q2_MIXED[Q: Was there a moment things\nfelt outside your hands?]
        A1_Q2_EXTERNAL[Q: Was there even one small\nmoment where you made a call?]
        A1_D3{Tally:\naxis1 dominant signal?}
        A1_R_INTERNAL[💡 Reflection:\nYou see your own hand in today.\nThat is agency.]
        A1_R_EXTERNAL[💡 Reflection:\nDifficult days pull attention outward.\nBut you chose something today.]
    end

    BRIDGE_1_2([🔗 Bridge:\nFrom how you handled → what you gave])

    subgraph AXIS2 ["AXIS 2 — ORIENTATION: Contribution vs Entitlement"]
        A2_OPEN[Q: Think of one interaction.\nWhich best describes it?]
        A2_D1{Decision:\nContribution or Entitlement signal?}
        A2_Q_CONTRIBUTION[Q: You gave today.\nWhat was your honest reason?]
        A2_Q_ENTITLEMENT[Q: Was there a gap between\nexpectation and recognition?]
        A2_Q2[Q: At end of day — did you\ngive more or take more?]
        A2_D2{Decision:\nGave more or took more?}
        A2_R_CONTRIBUTION[💡 Reflection:\nYou were oriented outward today.\nContribution is a choice.]
        A2_R_ENTITLEMENT[💡 Reflection:\nEntitlement shows up when\nwe feel unseen. What would giving first look like?]
    end

    BRIDGE_2_3([🔗 Bridge:\nFrom what you gave → who was in your view])

    subgraph AXIS3 ["AXIS 3 — RADIUS: Self-Centrism vs Altrocentrism"]
        A3_OPEN[Q: In today's significant moment,\nwho is in the picture?]
        A3_D1{Decision:\nNarrow or Wide radius?}
        A3_Q_SELF[Q: Was there a moment\nyou noticed others?]
        A3_Q_DYAD[Q: That person — what was\nyour primary concern?]
        A3_Q_WIDE[Q: What triggered your\nawareness of others?]
        A3_Q2[Q: If you replayed today,\nwhat would you change?]
        A3_D2{Decision:\nSelf or Other-focused regret?}
        A3_R_SELF[💡 Reflection:\nYour frame was mostly your own.\nWiden the lens by one person tomorrow.]
        A3_R_ALTROCENTRIC[💡 Reflection:\nYour view extended beyond yourself.\nThat is self-transcendence.]
    end

    SUMMARY([📋 SUMMARY\n3-axis reflection with interpolated text])
    END([✅ END\nSee you tomorrow.])

    A1_OPEN --> A1_D1
    A1_D1 -->|Sunny/Calm| A1_Q_HIGH
    A1_D1 -->|Cloudy/Stormy| A1_Q_LOW
    A1_Q_HIGH --> A1_D2_HIGH
    A1_Q_LOW --> A1_D2_LOW
    A1_D2_HIGH -->|Self-driven| A1_Q2_INTERNAL
    A1_D2_HIGH -->|External factor| A1_Q2_MIXED
    A1_D2_LOW -->|Control-seeking| A1_Q2_INTERNAL
    A1_D2_LOW -->|Wait/Frustrated| A1_Q2_EXTERNAL
    A1_Q2_INTERNAL --> A1_D3
    A1_Q2_MIXED --> A1_D3
    A1_Q2_EXTERNAL --> A1_D3
    A1_D3 -->|internal dominant| A1_R_INTERNAL
    A1_D3 -->|external dominant| A1_R_EXTERNAL
    A1_R_INTERNAL --> BRIDGE_1_2
    A1_R_EXTERNAL --> BRIDGE_1_2

    BRIDGE_1_2 --> A2_OPEN
    A2_OPEN --> A2_D1
    A2_D1 -->|Helped/Volunteered| A2_Q_CONTRIBUTION
    A2_D1 -->|Kept to self/Wanted credit| A2_Q_ENTITLEMENT
    A2_Q_CONTRIBUTION --> A2_Q2
    A2_Q_ENTITLEMENT --> A2_Q2
    A2_Q2 --> A2_D2
    A2_D2 -->|Gave more| A2_R_CONTRIBUTION
    A2_D2 -->|Took/Unsure| A2_R_ENTITLEMENT
    A2_R_CONTRIBUTION --> BRIDGE_2_3
    A2_R_ENTITLEMENT --> BRIDGE_2_3

    BRIDGE_2_3 --> A3_OPEN
    A3_OPEN --> A3_D1
    A3_D1 -->|Just me| A3_Q_SELF
    A3_D1 -->|One person| A3_Q_DYAD
    A3_D1 -->|Team/Others| A3_Q_WIDE
    A3_Q_SELF --> A3_Q2
    A3_Q_DYAD --> A3_Q2
    A3_Q_WIDE --> A3_Q2
    A3_Q2 --> A3_D2
    A3_D2 -->|Self-focused| A3_R_SELF
    A3_D2 -->|Other-focused| A3_R_ALTROCENTRIC
    A3_R_SELF --> SUMMARY
    A3_R_ALTROCENTRIC --> SUMMARY
    SUMMARY --> END

    style AXIS1 fill:#fef3c7,stroke:#d97706
    style AXIS2 fill:#dbeafe,stroke:#2563eb
    style AXIS3 fill:#dcfce7,stroke:#16a34a
    style START fill:#1e293b,color:#fff
    style END fill:#1e293b,color:#fff
    style SUMMARY fill:#7c3aed,color:#fff
    style BRIDGE_1_2 fill:#f1f5f9,stroke:#64748b
    style BRIDGE_2_3 fill:#f1f5f9,stroke:#64748b
```

## Node Count Summary

| Type | Count |
|------|-------|
| start | 1 |
| question | 11 |
| decision | 7 |
| reflection | 6 |
| bridge | 2 |
| summary | 1 |
| end | 1 |
| **Total** | **29** |

## Path Examples

**Victor / Contribution / Altrocentric path:**
START → A1_OPEN(Sunny) → A1_D1 → A1_Q_HIGH(I prepared well) → A1_D2_HIGH → A1_Q2_INTERNAL → A1_D3(internal) → A1_R_INTERNAL → BRIDGE_1_2 → A2_OPEN(Helped someone) → A2_D1 → A2_Q_CONTRIBUTION → A2_Q2(Gave more) → A2_D2 → A2_R_CONTRIBUTION → BRIDGE_2_3 → A3_OPEN(Team) → A3_D1 → A3_Q_WIDE → A3_Q2(Others affected) → A3_D2 → A3_R_ALTROCENTRIC → SUMMARY → END

**Victim / Entitlement / Self-centric path:**
START → A1_OPEN(Stormy) → A1_D1 → A1_Q_LOW(Wait and see) → A1_D2_LOW → A1_Q2_EXTERNAL → A1_D3(external) → A1_R_EXTERNAL → BRIDGE_1_2 → A2_OPEN(Deserved more credit) → A2_D1 → A2_Q_ENTITLEMENT → A2_Q2(Took more) → A2_D2 → A2_R_ENTITLEMENT → BRIDGE_2_3 → A3_OPEN(Just me) → A3_D1 → A3_Q_SELF → A3_Q2(Only me) → A3_D2 → A3_R_SELF → SUMMARY → END
```
