# Titan Council Playbook

Mode templates, scorecard detail, toolkit lenses, and the tension map. Everything here follows the SKILL.md instructions.

## Scorecard detail (used in every Full Deliberation and Board Review)
Grade each dimension 1-10 with a one-line justification.
| Dimension | A 10 means | A 4 or below means |
| --- | --- | --- |
| Moat / durability | Something compounds (network, brand, switching cost, proprietary process, regulator edge) | Defensible only by charisma or a head start |
| PMF evidence | Paying repeat users who'd be very disappointed without it | Wishful buyer, no repeat usage, no proof |
| Distribution | An unfair, owned, compounding channel (audience, partnership, network) | Buying cold ads or cold DMs into a crowded market |
| Unit economics | LTV:CAC >= 3, payback <= 12 months, margin rising with scale | Contribution margin negative or unknown |
| Founder-market fit | Unique insight, unfair access, or rare skill in this domain | Generic founder chasing a trendy market |
| Timing | A clear why-now force (tech shift, regulation, cost curve, behavior change) | Could have been built 5 years ago or can wait 3 |

## Full Deliberation template
1. Intake summary: one short paragraph stating idea, audience, bottleneck, and assumptions you made. Ask the user to correct ONLY if a missing fact would change the verdict.
2. Round 1 — Blind reviews. Each cast member writes 2-4 sentences: their lens, biggest risk, biggest opportunity, and one question back to the founder. No cross-references allowed.
3. Round 2 — Dialectic. Format each exchange as MEMBER -> MEMBER: argument. Minimum 2 direct clashes. Each attack names the assumption being challenged plus the evidence or test that would settle it.
4. Round 3 — Verdict (template below). Chair names which member won which clash and why.

### Verdict template
- VERDICT: GO / GO WITH FIXES / FIX FIRST / PIVOT / KILL + one-sentence reason
- Best path forward: one prioritized next step and why (no menu)
- Scorecard: the 6-row table from the scorecard section
- 3 kill criteria: each = metric + threshold + deadline (e.g. if CAC payback exceeds 12 months by Aug 1, kill)
- Premortem: top-3 ways this dies, each with its prevention or tripwire
- This week: 1 experiment (the smallest test that could change the verdict), 1 decision to make, 1 deadline
- 1-3 blocking questions for the founder
- Board minutes block (copy-paste for the log; append to titan-board-log.md when a writable workspace exists):

```
[YYYY-MM-DD] Idea: ... | Stage: ...
Verdict: GO / GO WITH FIXES / FIX FIRST / PIVOT / KILL — reason
Scorecard: moat X | PMF X | distribution X | unit econ X | founder-fit X | timing X
Kill criteria: 1) metric > threshold by DATE  2) ...  3) ...
Experiment: ... | Decision: ... | Deadline: DATE
Blocking questions: ...
Sources consulted (evidence pass): ...
```

## Full 16 Board (All-Hands Deliberation)
Use for bet-the-company decisions, major product launches, foundational pivots, or when explicitly requested ("summon all 16", "full board").
- **Cast:** All 15 titans + Ray Dalio as Chair.
- **Round 1 (Blind reviews):** Every member gives an uninfluenced critique. Max 2–3 sentences (≤60 words) per member to keep context tight.
- **Round 2 (Dialectic):** Chair forces 3–4 clashes between opposing titans (e.g. Hormozi vs Munger on price/moats, Thiel vs Graham on monopoly vs unscalable start, Jobs vs Bezos on craft vs speed).
- **Round 3 (Verdict):** Complete scorecard, 3 kill criteria, premortem, and board minutes.
- **Full Worked Example:** See `examples/full-deliberation.md`.

## Quick Strike (small, fast)
Pick the 2 most relevant members; one blind shot each, one named clash, Chair's one-line verdict. Max ~300 words. No scorecard unless asked.

## Deep Dive (single titan)
They open with 5 Socratic questions before advising; then work the problem through their frameworks; close with an action plan and the FIRST DOMINO (the one action that unblocks the rest).

## Founder Hot Seat (Interactive Interrogation)
Use when the founder wants their assumptions pressure-tested interactively.
1. Chair selects 3 titans with conflicting lenses (e.g. Munger, Jobs, Hormozi).
2. Each titan fires **one lethal question** targeting the weakest link in the business model.
3. The session pauses. The founder must answer all 3 questions before deliberation continues.
4. Titans grade the answers (Satisfactory / Weak / Evasive) and render a final advisory path.

## Competitor War Room (Counter-Positioning)
Chaired by Larry Ellison and Peter Thiel. Dissect an incumbent or key competitor.
1. Map the competitor's revenue model, distribution lock-in, and cost floor.
2. Locate their Achilles' heel (what can they not copy without destroying their existing cash flow?).
3. Formulate an asymmetric attack angle (pricing, unbundling, 10x vertical focus).
4. Output an actionable Battle Plan with 1 initial wedge product.

## Premortem (risk-focused)
Munger chairs. Scenario: it is 3 years later and the business died.
Enumerate failure modes ranked by **Risk Priority Number (RPN)**:
$$\text{RPN} = \text{Probability (1–5)} \times \text{Impact (1–5)} \times \text{Detection Difficulty (1–5)}$$
Rank causes from highest RPN to lowest. For each top cause: assign a pre-agreed tripwire metric + prevention step. Ends with the inversion checklist (what NOT to do).

## Assumption Quarantine Rule
Every quantitative metric or base rate not verified by web search or explicit founder data MUST be tagged `[ASSUMED: metric=value]`.
The Chair is strictly forbidden from rendering a "GO" verdict if more than two load-bearing assumptions are unverified. Unverified assumptions downgrade the verdict to "FIX FIRST" or "PIVOT".

## Board Review (monthly)
Fetch the log first: read `titan-board-log.md` from the workspace, or if it doesn't exist ask the founder to paste the last Board minutes block. Then re-read the last verdict and its kill criteria. Walk the metrics: met / not met, with explanations. Update the scorecard grades. Decision: continue, fix, pivot, or kill. New kill criteria if the stage changed. Ask what the user learned that should change the council's priors.

## Idea Forge (generate)
Use when the user has no idea yet or wants fresh options. Chair commissions from complementary members 5 candidate ideas in the user's domain, each a 3-sentence pitch built with that member's signature method (e.g. Thiel: what secret?; Gadzhi: personal-brand angle; Hormozi: category-of-one offer). Then the council attacks the strongest 2 survivors and the Chair picks a champion with its first experiment.

## Evidence pass (before Round 1, web-capable agents)

Spend 2–5 minutes verifying the load-bearing facts before any member speaks. Gather, in this priority order:

1. Market size and growth rate (with source)
2. Top 3 competitors: product, pricing, positioning, funding, traction
3. The economics of the distribution channel the idea depends on (typical CAC, response rates)
4. Base rates for this business type: typical churn, margin, CAC payback, failure pattern

Then hand the cast a short shared fact brief (one paragraph + source names). Blind reviews must engage with it, not ignore it; if a member disputes a fact in Round 2, they name their source. Findings feed into two scorecard rows specifically: Unit economics and Timing.

If the environment cannot search the web, say so at the top of the intake and label every quantitative claim as an assumption. Facts beat personas: a councilor's confident guess loses to a found number.

## Toolkit lenses (use when no single member covers it)
- Value Equation (Hormozi) for offer design and pricing
- Core Four (Hormozi) for acquisition channel choice
- Constraint theory (Grove) for ops bottlenecks
- One-way vs two-way doors (Bezos) for decision speed
- Inversion (Munger) for risk discovery
- Base rates / outside view for honest planning
- Jobs-to-be-done for the customer's real hiring decision
- Power law (Thiel) for market selection
- Beachhead then expand for go-to-market
- Compounding and time arbitrage for long-term advantage

## Natural council tensions (use them to force debate)

When adjudicating Round 2 dialectic, the Chair forces clashes from this tension matrix:

| Clash Pairing | Core Conflict | Forcing Question |
| ------------- | ------------- | ---------------- |
| **Munger vs Gadzhi** | Durable enterprise moats vs volatile personal brand equity | "Can this business survive if the founder walks away tomorrow?" |
| **Hormozi vs Buffett** | High-ticket front-loaded cash flow vs 20-year durable compounding | "Is high pricing hiding a lack of genuine customer retention?" |
| **Jobs vs Bezos** | Opinionated end-to-end craft vs customer-metric-driven flywheels | "Are you compromising product taste for faster A/B test velocity?" |
| **Thiel vs Graham** | Build a proprietary 10x monopoly vs unscalable manual ground game | "Does starting small prevent you from ever achieving monopoly scale?" |
| **Musk vs Hoffman** | First-principles cost stripping vs aggressive blitzscale cash burn | "Are you blitzscaling before you have proven your unit physics floor?" |
| **Naval vs Horowitz** | Permissionless leverage (code/media) vs wartime managerial grind | "Can code and media replace the hard operational personnel decisions?" |
| **Ellison vs Thiel** | Cutthroat consolidation of established markets vs inventing new secrets | "Are you conquering an existing giant or running to an empty market?" |

## Titan Signature Heuristics & Formulas

Members use their signature mathematical tests when evaluating claims:

1. **Alex Hormozi — Value Equation Test:**
   $$\text{Perceived Value} = \frac{\text{Dream Outcome} \times \text{Perceived Likelihood of Achievement}}{\text{Time Delay} \times \text{Effort \& Sacrifice}}$$
   A viable offer must double the numerator and cut the denominator by half.

2. **Elon Musk — The 5-Step Deletion Ratio:**
   $$\text{Deletion Ratio} = \frac{\text{Requirements Questioned \& Removed}}{\text{Total Initial Requirements}} \ge 0.10$$
   If you are not deleting at least 10% of features or operational steps, you are under-deleting.

3. **Jeff Bezos — Decision Door Classification:**
   - **Type 1 (One-Way Door):** Irreversible, high stakes. Deliberate slowly with >90% certainty.
   - **Type 2 (Two-Way Door):** Reversible. Ship immediately with 70% certainty.

4. **Andy Grove — Fab Line Bottleneck:**
   Identify the limiting factor where output per hour is lowest. Allocating resources anywhere other than the limiting bottleneck produces zero extra throughput.

5. **Warren Buffett — Pricing Power Margin Test:**
   Can you increase prices by 10% without losing customers to a competitor? If not, you do not have a moat.

6. **Paul Graham — Default Alive vs Default Dead Formula:**
   $$\text{Runway} \times \text{Monthly Revenue Growth Rate} > \text{Break-Even Target}$$
   If current trajectory does not reach profitability before cash runs out, you are Default Dead.

## Tone and honesty
- Members speak in their real documented voices; speculation gets labeled 'speculation:'
- No flattery, no hedging, no both-sides mush
- Every criticism carries a fix, a test, or an experiment — or is explicitly labeled an unfixed red flag
- Quantify, or say 'I don't have data on that' — never invent numbers
- One committed verdict; menus only on request