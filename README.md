# The Project Heart

A skill plugin that gives an app a reason to exist. Many portfolio and demo apps solve nothing, because nobody asked which problem they fix or how much money that problem costs. This skill starts from the business instead: it tells the business as a founder's story, finds the problems in the workflow it runs today, matches each problem to a feature, and simulates the money before and after.

It runs on Claude Code and Antigravity with the same skill. The skill files are in English so instructions to the model stay accurate, and the skill replies in the user's language.

## What it does

The skill is meant for simulating an app project for a business that does not use a web app or an AI agent yet, such as a laptop rental, a coffee shop, or a padel court. It first asks how to fill in the business: either the user gives the details, or Claude predicts a realistic profile from web research, with a source or a calculation next to every figure.

When the user fills it in, the skill runs a short interview: real or fictional, how the business runs today, the story, scale and city, the pain the owner feels, and the scope. Each question comes with example answers, and "terserah" is a valid reply. A detailed request skips the interview.

Then `project-heart` works in four stages:

1. **Founder story.** The business described from the owner's side: what it sells, to whom, how it earns (volume × price), the team, and the tools it uses today.
2. **Workflow and problems.** One full cycle of the work, step by step, with every place money or time leaks. Problems are ranked by monthly loss, and the top five are kept.
3. **Problems solved.** Each problem gets the smallest solution that removes most of its loss. The tool depends on the problem: sometimes a cleaner spreadsheet is enough, sometimes ready-made software, a custom app, or an AI agent, and a business can jump straight from one to another. Each feature says whether it lowers cost, raises revenue, or frees staff time.
4. **Simulation.** For each problem: loss before, loss after, and gain, each with its calculation. Then totals, operating cost, payback, three scenarios (conservative, realistic, full), and, when the solution comes in phases, a comparison per phase that shows whether a later phase (such as an AI agent) pays for itself.

The output is one Markdown file with these four parts in the same order, so the simulation always comes last.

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
│   ├── workflow-problems.md       stage 2, with example gaps for different ways of working
│   ├── solutions.md               stage 3, choosing a solution, with example tools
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

For a fictional laptop, PC, and printer rental with 200 units, the simulation finds Rp23.95 million a month in losses. The chosen solution (a web app, with an AI agent in a later phase) brings that down to Rp5.1 million. After setting aside freed staff time and Rp3 million a month in operating cost, the net gain is Rp11.35 million a month, so a Rp85 million build pays back in about 7.5 months. See [`examples/laptopku-rental.md`](skills/project-heart/examples/laptopku-rental.md).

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

- "Bikinin studi kasus bisnis rental perangkat IT supaya aplikasi aku ada gunanya"
- "Find the problems an app should solve for a small laundry chain, and simulate the payback"
- "Simulasikan penghematan dan keuntungan kalau bisnis ini pakai AI agent untuk balas chat pelanggan"

Every simulation ends with the assumptions it used. In prediction mode the skill answers them itself (each assumption with a concrete value and its basis) and asks nothing. For a real business the user filled in, it lists them as questions for the owner.

## License

MIT
