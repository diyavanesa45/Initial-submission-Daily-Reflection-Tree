# Write-Up: Design Rationale for The Daily Reflection Tree

## Why These Questions

The hardest design constraint in this assignment was not the data structure — it was writing questions that a tired person at 7pm would actually *answer honestly* rather than click through.

Most reflection tools fail at this. They ask leading questions ("Did you show leadership today?") or vague ones ("How did your day go?"). Both invite surface-level answers. The goal was to write questions where *every option is a dignified, legitimate answer* — so the employee doesn't feel pushed toward the "right" response.

**Axis 1 — Locus of Control:**
I opened with a weather metaphor deliberately. "Sunny / Stormy / Cloudy" is a non-threatening entry point. The person isn't being asked to evaluate themselves yet — just to describe. This lowers defensiveness and gets an honest signal about their emotional starting point. From there, the follow-up branches into either "what made it go well?" (when the day was positive) or "what was your first instinct?" (when the day was hard). The second question is the more revealing one — Rotter's research shows that locus of control is most visible under adversity, not success.

The key psychological insight I encoded: someone with an internal locus doesn't claim credit for everything. They claim *agency* — the belief that their choices matter even when outcomes are mixed. So I designed options that distinguish between "I prepared well" (internal) and "I got lucky" (external) — a distinction most reflection tools never make.

**Axis 2 — Contribution vs Entitlement:**
The research on psychological entitlement (Campbell et al., 2004) shows it's largely invisible to the person experiencing it. You can't ask "Were you entitled today?" and get a useful answer. So I used a displacement approach — asking about *a specific interaction* and *what their honest motivation was*. The option "I wanted to be seen as someone who steps up" vs "I genuinely wanted to help — no expectation attached" creates a real distinction that makes people think.

The second question in this axis ("did you give more or take today?") is intentionally blunt. It breaks the softness of the earlier question and forces a concrete accounting. This is inspired by Organ's OCB research — the distinguishing feature of contribution-oriented employees is that they think in terms of what they *gave*, not what they *earned*.

**Axis 3 — Radius of Concern:**
Maslow's 1969 paper on self-transcendence is underread because his pyramid is often cited in its 5-tier version. The sixth level — the one he added at the end of his life — argues that peak psychological health involves orienting beyond the self. I used this to design a "radius" question: who is literally in your mental picture when you think about today?

The options progress from narrow (just me) to wide (customers, society). This isn't a trick — some days are genuinely self-contained and that's fine. But the follow-up question forces reflection on what a wider or narrower lens would have meant.

---

## How I Designed the Branching

The tree makes three structural decisions:

**1. Signal tallying, not binary routing.**
Early draft had hard binary splits: positive day → internal path, negative day → external path. But this was too crude — someone can have a great day and still have an external locus ("I got lucky"). So I added a tally system where nodes emit signals (`axis1:internal`, `axis1:external`) and the routing decision happens at the end of each axis based on which signal is dominant. This allows more nuanced paths.

**2. Converging paths before each reflection.**
Both the internal and external sub-paths for each axis converge to a single decision node that reads accumulated signals. This means the reflection isn't determined by the first question — it's determined by the overall pattern of answers. A person who starts external but shows some internal awareness mid-axis gets the internal reflection. More honest.

**3. Bridges as psychological connectors, not just transitions.**
The bridge nodes ("You've looked at how you handled today. Now let's look at what you gave") aren't just navigation. They're reframes. The language of each bridge is designed to create a conceptual link between the axis just completed and the one beginning. This is why the axes must flow in sequence — Axis 1's insight (you had agency) primes Axis 2's question (so what did you do with it?).

**Trade-offs made:**
- Kept options to 4 per question (not 3 or 5). Three options force false trichotomies; five options cause choice paralysis at 7pm.
- Sacrificed depth for coverage. Each axis gets 2-3 questions rather than 5-6. The goal is insight, not exhaustion.
- Made reflections descriptive, not prescriptive. They say what the data shows, not what the person should do. This was a deliberate choice to avoid moralizing.

---

## Psychological Sources

- **Rotter, J.B. (1954)** — Internal vs External Locus of Control. The original scale uses agree/disagree items on beliefs about causality. I adapted this into situational questions about specific today-moments rather than general beliefs.
- **Dweck, C. (2006)** — *Mindset: The New Psychology of Success*. The growth/fixed distinction maps onto internal/external locus but at the level of *abilities* rather than events. I folded this in by designing options about adaptation ("I adapted quickly") vs. waiting for conditions to be right.
- **Campbell, W.K. et al. (2004)** — *Psychological Entitlement: Interpersonal Consequences and Validation of a Self-Report Measure*. The key finding: entitled individuals have a stable belief about deserving more, independent of context. This informed the "honest motivation" question in Axis 2.
- **Organ, D.W. (1988)** — *Organizational Citizenship Behavior*. Discretionary effort that exceeds formal job requirements. The Axis 2 questions are essentially a personal OCB audit.
- **Maslow, A.H. (1969)** — *Theory Z* / self-transcendence. The sixth level of the hierarchy — transcending the self to serve something larger. This is the theoretical backbone of Axis 3 and the source of the "radius of concern" metaphor.
- **Batson, C.D. (2011)** — Perspective-taking research. The distinction between sympathy (feeling *for* someone) and empathy (imagining their experience) informed the Axis 3 options: "I noticed but didn't act" vs. "I checked in, even briefly."

---

## What I'd Improve With More Time

1. **Persistence across sessions.** The summary currently synthesizes one day. With a backend, the tree could compare today's signals to last week's — "This is the third time this week your agency score leaned external. Is there a pattern worth examining?"

2. **Smarter interpolation.** Currently the summary uses simple `{axis1.dominant}` substitution. Richer templates would combine multiple answers into more personalized synthesis: "You said today felt '{A1_OPEN.answer}', and yet you also made a deliberate choice to '{A1_Q2_INTERNAL.answer}'. That's not consistent with victimhood."

3. **More granular signal decay.** Right now signals are equal-weight tallies. In a more sophisticated model, later questions in an axis would carry more weight than earlier ones — since the later questions ask for more reflective, considered answers.

4. **Axis 2→3 connector question.** The weakest transition in the current tree is Bridge 2→3. The link between "contribution orientation" and "radius of concern" is theoretically strong (Organ's OCB work connects them), but the bridge text doesn't yet make this connection explicit for the employee. I'd add a linking sentence.

5. **Team-level aggregation.** The most powerful use of this tool at scale is not individual reflection but team-level pattern detection: "Your team's average Axis 3 radius narrowed this week. Something systemic may be happening." This requires no LLM — just signal tallies across users.
