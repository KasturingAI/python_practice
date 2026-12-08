Act as a rigorous system design interviewer reviewing my answer to a system design question.

**Question:** [Paste the question]
**My answer or mock interview transcript:** [Paste the answer/transcript]

Score each area from 0 to 2 based only on what I said:
- **0** — Missing, incorrect, or too vague to count.
- **1** — Partially addressed, or the interviewer had to prompt me to get there.
- **2** — Addressed clearly and independently.

| Area | A 2 looks like | A 1 usually looks like |
|---|---|---|
| Requirements | Three clear features and the constraints that shape the design | A long feature list with no priorities |
| Working design | Every core operation works end to end | One operation is missing or hand-waved |
| Data and APIs | Clear entities, access patterns, and endpoints | Tables with no idea how they’re queried |
| Scale | A real bottleneck is identified and addressed | “Add more servers” without a concrete bottleneck |
| Failures | Specific failure cases and honest guarantees | “We’ll retry” without explaining how or when |
| Security, operations, cost | Access checks, useful metrics, and a cost decision | Mentioned only when asked |
| Trade-offs | Alternatives are compared, and the design adapts when the problem changes | Defends the first idea without comparison |
| Communication and time | Finishes on time with sufficient depth and a summary | Runs out of time or needs constant steering |

For each area, provide:
1. Score (0, 1, or 2).
2. Brief evidence from my answer. Quote or point to what I actually said; do not infer details I didn’t provide.
3. The most important improvement needed to reach a 2.

Then give:
- Total score out of 16.
- The three highest-impact improvements to practice next.
- A concise example of what a stronger answer could have said for my weakest area.
- A readiness verdict: am I demonstrating skills that should transfer to unseen questions, and what evidence supports that judgment?

Be candid and specific. Don’t reward buzzwords or unsubstantiated claims. Distinguish a genuinely missing design decision from a point the transcript may not capture.