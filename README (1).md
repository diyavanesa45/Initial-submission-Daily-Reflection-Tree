# Daily Reflection Tree

> A deterministic end-of-day reflection tool built for the DeepThought Fellowship Assignment.
> No LLM at runtime. Pure tree traversal. Fully auditable.

---

## What This Is

An end-of-day reflection agent that walks an employee through three psychological axes:

| Axis | Spectrum | Rooted In |
|------|----------|-----------|
| 1. Locus | Victim ↔ Victor | Rotter (1954), Dweck (2006) |
| 2. Orientation | Entitlement ↔ Contribution | Campbell et al. (2004), Organ (1988) |
| 3. Radius | Self-Centric ↔ Altrocentric | Maslow (1969), Batson (2011) |

The tool is fully deterministic: same answers → same path → same reflection. Every time.

---

## Repository Structure

```
daily-reflection-tree/
├── tree/
│   ├── reflection-tree.json     ← The tree (main deliverable)
│   └── tree-diagram.md          ← Mermaid visual diagram
├── agent/
│   └── agent.py                 ← Python CLI agent (Part B)
├── transcripts/
│   ├── persona-1-transcript.md  ← Victor/Contribution/Altrocentric path
│   └── persona-2-transcript.md  ← Victim/Entitlement/Self-centric path
├── write-up.md                  ← Design rationale (2 pages)
└── README.md                    ← This file
```

---

## Reading the Tree

The tree is stored in `tree/reflection-tree.json`. Each node has:

| Field | Description |
|-------|-------------|
| `id` | Unique identifier |
| `parentId` | Parent node (builds hierarchy) |
| `type` | `start`, `question`, `decision`, `reflection`, `bridge`, `summary`, `end` |
| `text` | What the employee sees. `{NODE_ID.answer}` is interpolated at runtime. |
| `options` | For questions: fixed choices. For decisions: routing rules. |
| `target` | Explicit jump target (for bridges/reflections crossing subtrees). |
| `signal` | What this node records: `axis1:internal`, `axis2:contribution`, etc. |

**Decision node routing rules:**
```
"answer=Option A|Option B:TARGET_NODE_ID"   → if last answer was A or B, go to TARGET
"signal=axis1:internal:TARGET_NODE_ID"       → if axis1 dominant = internal, go to TARGET
```

**State accumulation:**
Every `signal` field on a question or reflection node increments a tally:
```
axis1:internal  → state.signals.axis1.internal += 1
axis2:contribution → state.signals.axis2.contribution += 1
```
The dominant pole for each axis is used in routing and summary interpolation.

---

## Running the Agent

**Requirements:** Python 3.10+, no external packages needed.

```bash
# From the repository root:
python agent/agent.py
```

The agent:
1. Loads `tree/reflection-tree.json` (relative path auto-resolved)
2. Walks you through the tree with a character-by-character typed output
3. Saves your session to `sessions/session_YYYYMMDD_HHMMSS.json`

**Sample session files are NOT included** — run the agent to generate your own.

---

## Node Counts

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

---

## Design Philosophy

**No LLM at runtime.** This is a deliberate constraint. Reflection tools must be predictable and auditable. An LLM can hallucinate encouragement or give inconsistent advice across sessions. A well-designed tree gives the same quality every time — because a human encoded the intelligence into the structure.

**Fixed options only.** No free text. This forces the designer to decompose the full spectrum of human experience into a finite set of dignified, honest choices. That's the hard, valuable work.

**No moralizing.** Someone on the "victim" end of Axis 1 or the "entitlement" end of Axis 2 should leave the session with self-awareness, not shame. Every reflection acknowledges the legitimacy of where the person is before gently pointing toward growth.

---

## Psychology Sources

- Rotter, J.B. (1954). Social learning and clinical psychology.
- Dweck, C. (2006). Mindset: The New Psychology of Success.
- Campbell, W.K. et al. (2004). Psychological Entitlement: Interpersonal Consequences and Validation of a Self-Report Measure.
- Organ, D.W. (1988). Organizational Citizenship Behavior.
- Maslow, A.H. (1969). Theory Z / self-transcendence (the overlooked sixth level).
- Batson, C.D. (2011). Altruism in Humans. Oxford University Press.

---

*Built for DeepThought Growth Teams · Fellowship Assignment · 2024*
