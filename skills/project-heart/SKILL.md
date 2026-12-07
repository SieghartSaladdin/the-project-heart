---
name: project-heart
description: Builds the business case for an app. It tells a business as a founder's story, maps the workflow the business uses today, finds the problems that cost money, matches each problem to a solution that fits (for example a cleaner spreadsheet, ready-made software, a custom app, or an AI agent), and simulates the money before and after (losses, savings, new revenue, operating cost, payback). Use when the user wants to know what an app should solve for a business, wants a realistic case study instead of an empty demo app, or asks to simulate cost reduction, profit, or payback for an app. Also triggers on Indonesian requests such as "simulasi penghematan", "masalah bisnis apa yang bisa diselesaikan aplikasi", "bikin studi kasus aplikasi", "hitung balik modal aplikasi", or "biar aplikasi aku ada gunanya".
---

# project-heart

An app is only worth building when it lowers a business's costs or raises its revenue. This skill keeps that link visible: every feature points to a problem, and every problem has a money figure with its calculation shown.

Reply in the user's language. Write the output file in the language the user used.

## Rules

- Be brief. Use tables for numbers and short sentences for the rest. No roleplay narration or stage directions unless the user asks for a dialogue.
- Show where every loss figure comes from: quantity × rate × frequency ÷ period. A number without a calculation is not finished.
- Tag every input number: (A) for an assumption, (S) for a sourced figure with a link next to it, (S: pemilik) for a figure the owner gave (no link needed), (A/S) for a figure built from both (a sourced price at an assumed exchange rate). Statutory figures such as minimum wage or tax rates are (S), need a link, and must be the ones in force for the period simulated, with the year stated. A sourced price that may be out of date is (A/S) with its date. Never present an assumption as fact.
- Count lost sales of goods at their margin (price minus product cost and platform fees), not at the selling price. For rentals and services with little variable cost, the price is close enough. Goods already delivered but never billed count at full price, since their cost is already spent. Say which one you used.
- Every feature names the problem it solves, how it works in one sentence, and its effect: lower cost, higher revenue, or freed staff time. A feature that serves two problems appears in both rows.
- Keep money and staff time apart even when one cause produces both (slow chat replies lose bookings and also eat admin hours): one problem section, two script items.
- Keep freed staff time apart from cash. It becomes money only if the staff move to paid work or a hire is avoided, so it never goes into the cash total.
- Improvements are rarely 100%. State the rate (for example 70% of missed charges collected) and one reason it is not higher. A loss can drop to zero only when its cause is removed outright (the loss-making unit is sold); say so in the row.
- Run the arithmetic through `scripts/simulate.py` and paste its tables. Do not add up totals by hand. The script takes each part of a problem as its own item, so multi-part problems need no hand subtotals.
- Do not claim the app solves problems no app can solve, such as weak demand or prices above the market. Name them as outside the app's reach.
- Tool names in this skill (spreadsheets, web apps, AI agents, and so on) are examples. Do not steer every case toward the same tool.

## Workflow

### Interview first

Do not analyze until you know the business. Read what the user already said, then ask in one message for what is still missing, at most six short questions. Give each question two or three example answers so the user can reply in a few words, and say that "terserah" (or "you decide") is a valid answer.

Cover only what is missing:

1. Real or simulated: is this the user's own business, a business they plan to start, or a fictional case for practice or a portfolio?
2. Stage: just an idea, already running on notes, spreadsheets, and chat, already using ready-made software, or already has its own app?
3. The story: what it sells, to whom, how long it has run, and what worries the owner most.
4. Scale and place: units or stock, staff, customers or orders per month, monthly revenue (rough ranges are fine), and the city, since wages and prices depend on it.
5. Pain the user already feels, if any: for example lost items, late payments, slow replies, wrong stock.
6. Scope: the full case study (all four parts) or only one part, and any solution they want to test (for example "can an AI agent help?").

Ask whenever any of these is unknown: real or fictional, stage, scale, or city. A one-line request such as "bisnis sewa laptop" therefore always gets the interview. A request that already gives all four needs no questions; go straight to the stages. When you do ask, wait for the answer before writing anything. After the answer, ask a follow-up only if a missing figure would change the result a lot; otherwise assume it, tag it (A), and go on.

- If the user answers "terserah" or skips a question, choose a plausible answer, say what you chose in one line of the file's opening note, and continue.
- If the user describes a real business, use every number they gave, tagged (S: pemilik), and assume the rest, tagged (A). Make the closing questions cover the assumed figures that move the result most.
- If the user wants a fictional case, say it is fictional in the first line of the file.

### Stages

Then go through the four stages without stopping, unless the user asks to review a stage.

1. **Founder story.** Describe the business from the owner's side: what it sells, to whom, how it earns, the team, and the tools it runs on. See `references/founder-story.md`.
2. **Workflow and problems.** Describe how the business works today with whatever it uses, walk through the daily work, list where money or time leaks, and rank the problems by monthly loss. Keep the five or six largest as the main problems. See `references/workflow-problems.md`.
3. **Problems solved.** Describe how the business will work after the change, then for each main problem pick the solution that removes most of its loss, say why a cheaper option falls short, and say whether it lowers cost, raises revenue, or frees staff time. Any tool or mix of tools is fine, and any jump from the current way of working is fine if the problems justify it. See `references/solutions.md`.
4. **Simulation.** For each problem, show the loss before, the loss after, and the gain, each with its calculation. Then run the script for the totals, operating cost, scenarios, and payback. See `references/simulation.md`.

When web search is available, research the inputs that have public data before inventing them: local wages, payment and messaging fees, software and AI prices, real fraud or loss patterns in the industry, development prices. See `references/research.md`.

## Output

Write one Markdown file, `STUDI-KASUS.md` (or a name the user prefers), using `references/output-template.md`. It always has four parts in this order, and the simulation always comes last:

1. Founder story: the business, how it earns, the team.
2. Current workflow and its problems: how the business works today, the steps of the work, and the main problems ranked by monthly loss.
3. Problems solved: how the business will work after the change, why not a cheaper option, and for each problem the solution and its effect, with phases and three-month targets.
4. Simulation: before, after, and gain per problem, then the script's tables (summary, operating cost, totals, scenarios, and results per phase when there are phases), then the questions for the owner.

If the user asks for only one part, write only that part. `examples/laptopku-rental.md` is a finished example.

Before handing over, check:

- The four parts are in order, and the simulation is last.
- Every loss row has a calculation, and every input is tagged (A), (S), or (A/S), with links for (S).
- The problem list in part 2 has the same problems and order as the simulation, and its total equals the script's "Kerugian sebelum".
- The totals come from `scripts/simulate.py`, pasted as printed, and the script printed no warnings. When the solution has phases, the per-phase table says whether each later phase pays for itself, and the file says so in one sentence.
- Freed staff time is shown but excluded from the cash total.
- The file says which figures must be checked with the real business owner.
- The copy has no em dashes and no buzzwords, and the only bold text is the net gain row.
