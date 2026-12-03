# The Project Heart

A skill plugin that gives an app a reason to exist. Many portfolio and demo apps solve nothing, because nobody asked which problem they fix or how much money that problem costs. This skill starts from the business instead: it tells the business as a founder's story, finds the problems in the workflow it runs today, matches each problem to a feature, and simulates the money before and after.

It runs on Claude Code and Antigravity with the same skill. The skill files are in English so instructions to the model stay accurate, and the skill replies in the user's language.

## What it does

The skill `project-heart` works in four stages:

1. **Founder story.** The business described from the owner's side: what it sells, to whom, how it earns (volume × price), the team, and the tools it uses today.
2. **Workflow and problems.** One full cycle of the work, step by step, with every place money or time leaks. Problems are ranked by monthly loss, and the top five are kept.
3. **Problems solved.** Each problem gets the smallest feature that removes most of its loss: a web app, an AI agent, an automation, or ready-made software when that is enough. Each feature says whether it lowers cost, raises revenue, or frees staff time.
4. **Simulation.** For each problem: loss before, loss after, and gain, each with its calculation. Then totals, operating cost, payback, and three scenarios (conservative, realistic, full).

Rules the skill keeps:

- Every loss figure shows its calculation, and every input is tagged (A) assumption or (S) sourced with a link.
- Freed staff time is shown but kept out of the cash total.
- No improvement is 100%, and each rate comes with a reason.
- Totals come from `scripts/simulate.py`, not from mental arithmetic.

## Files

```
skills/project-heart/
├── SKILL.md                       the workflow and rules
├── references/
│   ├── founder-story.md           stage 1
│   ├── workflow-problems.md       stage 2, with common problems of spreadsheet-run businesses
│   ├── solutions.md               stage 3, choosing between spreadsheet, low-code, ready software, custom app, AI agent
│   ├── simulation.md              stage 4, formulas and scenarios
│   ├── research.md                which inputs to look up and how to cite them
│   └── output-template.md         the Markdown file the skill writes
├── scripts/
│   └── simulate.py                totals, scenarios, and payback from a JSON input (Python 3, no dependencies)
└── examples/
    ├── laptopku-rental.md         a finished simulation for a fictional IT equipment rental
    └── laptopku-rental.json       its input for simulate.py
```

## Example

For a fictional laptop, PC, and printer rental with 200 units, the simulation finds Rp23.95 million a month in losses. A web app brings that down to Rp5.1 million. After setting aside freed staff time and Rp3 million a month in operating cost, the net gain is Rp11.35 million a month, so a Rp85 million build pays back in about 7.5 months. See [`examples/laptopku-rental.md`](skills/project-heart/examples/laptopku-rental.md).

Run the calculator yourself:

```bash
python3 skills/project-heart/scripts/simulate.py skills/project-heart/examples/laptopku-rental.json
```

## Install on Claude Code

Try it without installing:

```bash
claude --plugin-dir ./the-project-heart
```

Install from GitHub:

```bash
claude plugin marketplace add SieghartSaladdin/the-project-heart
claude plugin install the-project-heart@the-project-heart-marketplace
```

## Install on Antigravity

```bash
agy plugin validate --strict ./the-project-heart
agy plugin install ./the-project-heart
agy plugin list
```

## Using it

Ask in your own words, for example:

- "Bikinin studi kasus bisnis rental perangkat IT supaya web app aku ada gunanya"
- "Find the problems an app should solve for a small laundry chain, and simulate the payback"
- "Simulasikan penghematan dan keuntungan kalau bisnis ini pakai AI agent untuk balas chat pelanggan"

All figures in a simulation are estimates until checked with the real business owner. The skill ends every simulation with the questions to ask.

## License

MIT
