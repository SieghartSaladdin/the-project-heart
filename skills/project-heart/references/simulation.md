# Stage 5: savings simulation

Every number runs through `scripts/simulate.py`. Put each problem's `calc` (the before formula with tags) and `limit` (the improvement rate and one reason) in the JSON input, so the script prints the formula table and the results together and nothing is added up by hand.

## What is counted

| Counted | Not counted |
|---|---|
| Money recovered: fees and fines now billed, sales no longer lost, costs no longer paid | Build cost, maintenance, developer hours (the developer builds and maintains it) |
| Staff time freed, valued at what the business pays per hour | Payback period (there is no upfront cost to pay back) |
| Running cost: server, database, domain, LLM API, WhatsApp API, payment fees | Depreciation or one-time asset sales |

`simulate.py` warns when it finds `build_cost` or an operating cost line named like labour (maintenance, build, jasa).

## Loss before

```
loss per month = how many × how often × cost of one
```

- Use the business's own volumes and prices from Stage 1.
- Deduct the Stage-0 share first and pass only the residual as `before`, with the deduction visible in `calc`.
- Staff time: `hours per month × hourly cost`, where hourly cost is the monthly wage (minimum wage or stated salary) × 1,10 for BPJS ÷ 173 hours. Pass the hours as `hours` so the totals show them.

Examples from the laptop rental:

| Problem | Calculation | Loss/month |
|---|---|---:|
| Copying chats into the Sheet | 3 admins × 1,5 h/day × 26 days = 117 h × Rp36,43 rb/h | 4,26 jt |
| Late fees not billed | 60 late returns × 1,5 days × Rp100 rb = Rp9,00 jt; the Sheet formula and SOP already collect 70%, residual 30% | 2,70 jt |
| Double booking | 3 cases × Rp350 rb substitute from a partner + courier, only high-spec units at peak (at 50% utilisation other cases get another unit) | 1,05 jt |

## Loss after and effect type

```
loss after = loss before × (1 − rate)
```

- `revenue`: money not earned or not collected. For goods, count the margin, not the price; for rentals and services with almost no variable cost, the price is close enough. Lost demand only where capacity was idle, and only what the earlier phases do not already catch.
- `cost`: money spent or lost (substitute units, refunds, unauthorized discounts).
- `capacity`: staff time freed. Shown next to money in brackets, never added to it.

Every item also has `solution`: `webapp` or `agent`. Problems listed under `Cukup Excel/SOP` are not in the JSON.

## Growth scenario

Set `growth` in the JSON (default 2). The script multiplies every problem by it, because more records mean more hours and more errors, and shows the freed hours as people (173 hours a month each). Running costs stay fixed unless marked: `"scales": true` for costs that grow with volume (LLM per chat, messages), or `"growth_value"` for an exact figure when a free tier or price step makes the cost non-linear (WhatsApp's 1.000 free service messages, for example). The people figure is the hire avoided at that size, and the case study's impact table shows it next to today's numbers.

## Running cost

Give every `opex_breakdown` line its `solution` and `phase`, so the script can compare web app against agent and show each phase.

- Include fees the design creates: WhatsApp API messages (check the current Meta rate card and free tier; from 1 October 2026 service messages are charged per message after 1.000 free per month per number), LLM API per conversation, payment gateway fees.
- Foreign prices: tag the price (S), convert at a recent rate you state with its month (A), add Indonesian VAT on digital services where it applies, tag the result (A/S). Use the same rate for every amount in that currency.
- WhatsApp per-message rates sit in Meta's rate card (CSV or PDF). If you cannot open it, use a reseller's published rate, tag it (A/S), name the reseller, and put the rate in the sensitive assumptions.
- When one fee dominates (for example a QRIS fee on every booking), compare a cheaper design and say which one the project uses.

## Run the script

```bash
python3 scripts/simulate.py inputs.json
```

It prints, under `###` headings:

1. Calculation basis and improvement caps
2. Summary per problem (solution, effect, before, after, saving, reduction bar)
3. Running cost per month
4. Monthly totals: money saved, staff time with hours, running cost, net (money only) and net (money + staff time)
5. Web app versus AI agent (when both appear), with a note if one does not cover its own running cost
6. The growth scenario: now versus at the growth factor, with hours, people, money, and running cost
7. Result per phase (when there are two or more phases)
8. One closing sentence

It exits with code 1 and prints warnings to stderr on negative values, undefined phases, unknown solution types, worsening losses, build costs, or labour in running cost. Fix every warning before pasting.

## Closing assumptions

- **Predicted or fictional:** `### Asumsi kunci sensitif`, 4 to 6 assumptions that move the result most (`Parameter | Nilai dipakai | Kalau berubah`), each with what happens if it halves or doubles. Include any Stage-0 share that decides whether a problem is built.
- **Real business:** `### Yang perlu dicek ke pemilik bisnis`, 3 to 5 questions for the most sensitive (A) figures, with the value used now and its effect.
