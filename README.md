# The Project Heart

A skill plugin for developers who want to build a project but keep getting stuck on the first question: what problem should it solve, and should it be a web app or an agentic AI?

Many portfolio apps solve nothing, because nobody asked which problem they fix or what that problem costs. `project-heart` starts from a business instead. It finds where the business's current tools break, keeps only the problems a spreadsheet and an SOP cannot fix, decides per problem between a web app and an AI agent, describes what to build, and simulates the monthly savings. The result is a case study you put in your project repo, so whoever opens it (a recruiter, a client, another developer) sees the reasoning behind the code.

It runs on Claude Code and Antigravity with the same skill. The skill files are in English so instructions to the model stay accurate, and the skill replies in the user's language.

## What it does

You name a business type and a city. Either you fill in the details, or the skill predicts a realistic business from a few focused web searches. The starting point can be paper, Excel, and WhatsApp, or a web app the business already has.

The skill then writes one Markdown file, `docs/CASE-STUDY.md` by default:

- **Opening and impact.** One sentence on what the project does, then staff hours freed, money recovered, running cost, and net saving per month.
1. **The business.** One fact table plus a few sentences of a day at the business.
2. **The problems.** A workflow diagram, the problems that survive the Stage-0 filter with their monthly cost, and what a spreadsheet or SOP already fixes.
3. **Solution decision.** Per problem: web app or agentic AI, and why not the other options. Plus an honest comparison with ready-made software for that niche.
4. **What gets built.** Build order, MVP features, the main user flow, core data tables, and a small architecture diagram.
5. **Savings simulation.** Verbatim output from `scripts/simulate.py`, including a web app versus AI agent comparison.
6. **Sources.** Every sourced figure with a link to the page that holds it.

It also gives you a short block to paste into your project README. Ask for a deck and it turns the case study into slides (PPTX and PDF) following [antislop](https://github.com/miqdadbadjuber/anti-slop) rules for copy, visual design, and data; those rules apply to the deck only.

Rules the skill keeps:

- **No build cost, no maintenance fee, no payback.** You build it. Only running cost counts: server, database, LLM API, WhatsApp API, payment fees.
- **Staff time is shown next to money, never mixed in.** Hours freed are valued at wage cost, with a plain note on when they actually become money.
- **Problems must be real.** Anything a disciplined Google Sheet, Form, or SOP fixes is not built. A held or double-booked slot only counts when it displaced other demand. The same SOP cannot both fix a problem and leave it counted.
- **An agent has to earn its running cost.** The simulation shows the agent's net separately, so a recruiter can see you did not add AI just because it is AI.
- **Every number is traceable.** Each input is tagged as an assumption, a sourced figure, or both, and the totals come from the script.

## Files

```
skills/project-heart/
├── SKILL.md                       the workflow and rules
├── references/
│   ├── business-profile.md        stage 1: fact table and a day at the business
│   ├── workflow-problems.md       stage 2: walking the workflow, Stage-0 filter, logic checks
│   ├── solutions.md               stages 3 and 4: web app vs agentic AI, what gets built
│   ├── simulation.md              stage 5: what is counted and how
│   ├── research.md                which inputs to look up and how to cite them
│   ├── deck.md                    optional presentation: antislop rules for slides only
│   └── output-template.md         the case study template and README block
├── scripts/
│   └── simulate.py                monthly savings, web app vs agent, per phase (Python 3, no dependencies)
└── examples/
    ├── laptopku-rental.md         a finished case study for a fictional laptop rental
    ├── laptopku-rental.json       its input for simulate.py
    ├── laptopku-rental.pptx       the same case study as a 12-slide deck
    └── laptopku-rental.pdf        the deck exported to PDF
```

## Example

For a fictional 120-laptop rental in Jakarta that runs on WhatsApp and a shared Google Sheet, the skill leaves handover photos, service reminders, and deposits to a Google Form and an SOP. It builds a web app for booking by serial number, automatic late fees, and an automatic daily recap, which saves **+Rp2,10 jt a month** in money plus 70 admin hours. An AI agent that answers WhatsApp chats frees another 22 hours, but its WhatsApp and LLM fees exceed the orders it saves, so the case study says plainly that it only makes sense if those hours get used. See [`examples/laptopku-rental.md`](skills/project-heart/examples/laptopku-rental.md).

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

- "Aku bingung mau bikin project apa, bikinin studi kasus rental laptop di Jakarta, prediksi aja"
- "Should a laundry chain in Bandung get a web app or an AI agent? I want to show both in my portfolio"
- "Bisnis ini sudah punya web app booking, masalah apa yang cocok diselesaikan agen AI?"

Every case study ends with the assumptions that move the result most. In prediction mode they appear as `Asumsi kunci sensitif`, each with what happens if it changes. For a real business they appear as questions to check with the owner.

## License

MIT
