---
name: project-heart
description: Builds the business case for an app. It tells a business as a founder's story, maps the workflow the business uses today, finds the problems that cost money, matches each problem to a web app, AI agent, or automation feature, and simulates the money before and after (losses, savings, new revenue, operating cost, payback). Use when the user wants to know what an app should solve for a business, wants a realistic case study instead of an empty demo app, or asks to simulate cost reduction, profit, or payback for an app. Also triggers on Indonesian requests such as "simulasi penghematan", "masalah bisnis apa yang bisa diselesaikan aplikasi", "bikin studi kasus web app", "hitung balik modal aplikasi", or "biar web app aku ada gunanya".
---

# project-heart

An app is only worth building when it lowers a business's costs or raises its revenue. This skill keeps that link visible: every feature points to a problem, and every problem has a money figure with its calculation shown.

Reply in the user's language. Write the output file in the language the user used.

## Rules

- Be brief. Use tables for numbers and short sentences for the rest. No roleplay narration or stage directions unless the user asks for a dialogue.
- Show where every loss figure comes from: quantity × rate × frequency ÷ period. A number without a calculation is not finished.
- Tag every input number as **(A)** assumption or **(S)** sourced, and link each source. Never present an assumption as fact. A fictional business is labeled fictional at the top of the file.
- Every feature names the problem it solves, how it works in one sentence, and its effect: lower cost, higher revenue, or freed staff time.
- Keep freed staff time apart from cash. It becomes money only if the staff move to paid work or a hire is avoided, so it never goes into the cash total.
- An improvement is never 100%. State the rate (for example 70% of missed charges collected) and one reason it is not higher.
- Run the arithmetic through `scripts/simulate.py`. Do not add up totals by hand.
- Do not claim the app solves problems no app can solve, such as weak demand or prices above the market. Name them as outside the app's reach.

## Workflow

Ask at most three questions in one message, and only for what is missing: which business (real, or a fictional one the user wants), its scale (units, staff, monthly revenue), and the tools it uses today. If the user does not know, propose a plausible fictional business, say it is fictional, and continue.

Then go through the four stages without stopping, unless the user asks to review a stage.

1. **Founder story.** Describe the business from the owner's side: what it sells, to whom, how it earns, the team, and the tools it runs on. See `references/founder-story.md`.
2. **Workflow and problems.** Walk through the daily workflow, list where money or time leaks, and rank the problems by monthly loss. Keep the top five as the main problems. See `references/workflow-problems.md`.
3. **Problems solved.** For each main problem, pick the feature that solves it (web app, AI agent, automation, or an off-the-shelf tool when that is enough), and say whether it lowers cost, raises revenue, or frees staff time. See `references/solutions.md`.
4. **Simulation.** For each problem, show the loss before, the loss after, and the gain, each with its calculation. Then total them, subtract operating cost, and compute payback. See `references/simulation.md`.

When web search is available, research the inputs that have public data before inventing them: local wages, payment and messaging fees, identity verification prices, real fraud patterns in the industry, software and development prices. See `references/research.md`.

## Output

Write one Markdown file, `SIMULASI.md` (or a name the user prefers), using `references/output-template.md`. It holds the six-or-fewer problem sections (before, after, gain) and the totals table. Put the founder story and the problem list above the simulation only if the user asked for the full case. `examples/laptopku-rental.md` is a finished example.

Before handing over, check:

- Every loss row has a calculation, and every input is tagged (A) or (S).
- The totals come from `scripts/simulate.py` and match the tables.
- Freed staff time is shown but excluded from the cash total.
- The file says which figures must be checked with the real business owner.
- The copy has no em dashes, no buzzwords, and bold only on the final net figure.
