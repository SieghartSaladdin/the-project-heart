# Stage 4: simulation

For each problem, show three rows: the loss before, the loss after, and the gain. Then total them with `scripts/simulate.py`.

## Loss before: build it from the founder story

Every loss is a product of figures the reader can check:

```
loss per month = how many × how often × cost of one ÷ period
```

Examples from the laptop rental case:

| Problem | Calculation | Loss/month |
|---|---|---:|
| Units stuck in repair | 13 units a month × 21 days ÷ 30 = 9.1 units out of service; at 7 days only 3, so 6 units × Rp900 rb rent | 5.4 jt |
| Late fees not charged | 50 late rentals × 2 days × Rp50 rb = Rp5 jt, half collected | 2.5 jt |
| Staff time on manual recaps | 3 admins × 2.5 hours a day = one full-time admin at the minimum wage plus social security | 6.5 jt |
| Internal errors and fraud | 1% of revenue (ACFE puts the average at 5%) | 1.85 jt |

Use the volumes from the founder story (rentals, units, staff) so the numbers agree with each other.

## Loss after and gain

```
loss after = loss before × (1 − improvement rate)
gain       = loss before − loss after
```

Classify each gain:

- `revenue`: money that was never earned or never collected (idle units rented out, fees charged). For goods, count the margin (price minus product cost and platform fees), not the selling price
- `cost`: money that was spent or lost (stolen units, repairs paid under warranty, fraud)
- `capacity`: staff time freed. Shown, but kept out of the cash total

A problem with two effects (part revenue, part cost) becomes two items in the script input, one per effect. A problem with several parts (late fees, damage, overuse) becomes one item per part, so the script adds them up.

## Build cost

Pick the case that fits and say which one in the file:

| Case | Build cost | Operating cost |
|---|---|---|
| A developer or agency builds it | Their price per phase | Hosting, fees, maintenance (about 10 to 15% of the build cost a year) |
| The owner or the user builds it | Their hours × an hourly rate (A), or 0 if they choose not to count it, stated in the file | Hosting and fees |
| Ready-made software or an AI service on subscription | Setup or migration cost only, often 0 | The subscription per month plus usage fees |

When the business is predicted, look up the price as well (freelance or agency rates for that scope in that city) and tag it (S) or (A/S). If no price is found, estimate it from days of work × a day rate, tag it (A), and give that basis; do not leave it as a question.

With a build cost of 0 the script reports the net gain from the first month instead of a payback period.

## Phases

When the solution comes in phases, give each item and each operating cost entry a `phase` number, and list the phases with their cost in `phases`. The script then adds a table with the result after each phase. Use it to answer questions such as "is the AI agent worth adding?". Next to the cumulative figures, the table shows what each phase adds on its own and how long that phase alone takes to cover its cost, so a cheap first phase cannot hide an expensive later one. The script adds a line when a later phase lowers the net gain or pays back slower than the one before, and names the phase with the fastest payback; repeat that conclusion in one sentence for the owner.

When two phases attack the same loss, do not count the loss twice. Split it into the parts each phase removes (for example chats lost during office hours, fixed by the web app in phase 1, and chats lost at night, fixed by the AI agent in phase 2), and make each part its own item.

## Operating cost and payback

List what the solution costs to run each month, with its own calculation: hosting, subscriptions, messaging fees per message, AI usage, identity checks per new customer, maintenance, and a buffer. Include new fees the solution itself creates, such as payment fees (QRIS MDR, virtual account charges) once payments move online. Put them in `opex_breakdown`; the script prints them as a table.

```
net per month = (revenue gains + cost gains) − operating cost
payback months = build cost ÷ net per month
```

Report three scenarios so the reader can see the range:

| Scenario | Counts |
|---|---|
| Conservative | Cost gains only. When most of the gain comes from higher sales, this scenario can show no payback; the script adds a line saying so |
| Realistic | Cost and revenue gains. Use this one in proposals |
| Full | Adds freed staff time |

## Run the numbers

Write the inputs to a JSON file and run:

```bash
python3 scripts/simulate.py inputs.json
```

Each item takes `before` and either `after` or `rate` (the share of the loss removed); the script works out the rest. It prints, with `###` headings ready to paste under part 4: a summary per problem, the operating cost table, the monthly totals, the three scenarios, and a closing sentence on payback. It warns (on stderr, exit code 1) when the operating cost breakdown does not add up, a rate is outside 0 to 1, or a loss grows after the change. The input format is at the top of the script. Paste its output as printed instead of retyping figures.

## Close with the assumptions

List every (A) figure once at the end. How depends on who filled in the business:

- Predicted, fictional, or "terserah": answer the questions yourself. Write each of the five or so (A) figures that move the result most as a question with a concrete predicted answer that matches the figures used ("How many units go to repair each month? 13 units, about 21 days each"), plus its basis. Ask the user nothing.
- A real business the user filled in: phrase the same figures as questions for the owner, each with the value used now.
