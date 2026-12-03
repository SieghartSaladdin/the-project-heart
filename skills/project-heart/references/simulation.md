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

- `revenue`: money that was never earned or never collected (idle units rented out, fees charged)
- `cost`: money that was spent or lost (stolen units, repairs paid under warranty, fraud)
- `capacity`: staff time freed. Shown, but kept out of the cash total

## Operating cost and payback

List what the solution costs to run each month, with its own calculation: hosting, messaging fees per message, identity checks per new customer, maintenance (about 10 to 15% of the build cost a year), and a buffer.

```
net per month = (revenue gains + cost gains) − operating cost
payback months = build cost ÷ net per month
```

Report three scenarios so the reader can see the range:

| Scenario | Counts |
|---|---|
| Conservative | Cost gains only |
| Realistic | Cost and revenue gains. Use this one in proposals |
| Full | Adds freed staff time |

## Run the numbers

Write the inputs to a JSON file and run:

```bash
python3 scripts/simulate.py inputs.json
```

The script prints the totals table and the three scenarios in Markdown, and warns when the operating cost breakdown does not add up. The input format is at the top of the script. Copy its output into the file instead of retyping figures.

## Mark what needs checking

End with the five or so (A) figures that move the result most, phrased as questions for the owner ("How many units go to repair each month, and for how many days?").
