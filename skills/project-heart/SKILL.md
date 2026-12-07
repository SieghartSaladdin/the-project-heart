---
name: project-heart
description: Helps a developer pick a web app or AI agent project that solves a real business problem, then writes a portfolio-ready case study for the project repo. It finds what breaks in a business's conventional tools (paper, Excel, WhatsApp) or existing web app, drops what a spreadsheet or SOP already fixes, decides per problem between a web app and an agentic AI, describes what to build, and simulates monthly savings (staff hours, money recovered, running cost; no build cost, since the developer builds it). The developer fills in the business or lets Claude predict it from research. Use when a developer does not know what their app should solve, wants a realistic case study instead of an empty demo, asks whether a feature should be a web app or an AI agent, or wants to show business impact in a portfolio. Also triggers on Indonesian requests such as "bingung mau bikin project apa", "web app atau agentic AI", "bikin studi kasus aplikasi", "simulasi penghematan", or "biar aplikasi aku ada gunanya".
---

# project-heart

Many portfolio apps solve nothing, because nobody asked which problem they fix or what that problem costs. This skill starts from the business: it finds the problems, picks web app or agentic AI per problem, says what to build, and shows the monthly savings. The result is a case study a developer puts in the project repo so recruiters, clients, and other developers see the reasoning behind the code.

Reply in the user's language and write the case study in that language.

## Who it is for

- **The user is a developer** looking for a project with a real reason to exist.
- **The reader is someone opening the repo:** a recruiter, a client, or another developer. The file reads in the order of the reasoning: the business, its problems, the solution, what gets built, and only then the impact. The reasoning has to survive a reader who knows the business.

## Rules

### Problems must be real

- Every problem comes from the records the business keeps, not from money leaks, sales stories, or a feature list. List the operational areas (stock and schedule, orders, customers and documents, contracts, billing, condition and service, bookkeeping), what each area records and how fast it grows, then ask what breaks when the business is twice its size. See `references/workflow-problems.md`.
- **App relevance test:** keep a problem only if the fix is storing, finding, linking, locking, or computing records, or reading free-form input. Sales speed, negotiation, discounts given by people, pricing, and staff discipline are not app problems.
- Money counts only when a record error directly causes it (a fine never billed because the return time was not recorded, a substitute unit because the same unit was promised twice). Never estimate clients who left because the business was slow.
- Apply the **Stage-0 filter** to every problem: what share disappears with a disciplined Google Sheet, Google Form, and a basic SOP at zero cost? A problem solved 70% or more goes under `Cukup Excel/SOP` and is not built. A partial fix is deducted first, and only the residual is simulated.
- Apply the filter consistently. If a Stage-0 SOP is listed (for example "require a 50% deposit"), no problem that SOP fixes may still appear as a loss.
- A lost booking or a held slot costs money only when it displaces other demand or forces a paid substitute. Lost demand counts only where capacity was idle and the customer could not get data the business has (availability, price).
- Later phases start from what earlier phases leave. If the phase-1 web app already catches part of a problem (for example a public booking page catches some night customers), the agent's loss is only the rest.
- Risks that exist with any tool (theft, weak demand, prices above market, supplier delays) go under `Di luar ranah aplikasi` and stay out of the numbers.
- Compare the most relevant ready-made software for that niche by name, price, and the concrete gap it leaves. If it covers the problem well, say so.

### Web app or agentic AI, per problem

- Choose per problem, not per project. See `references/solutions.md` for the criteria.
- Web app: structured data, clear rules, several people working on the same records, things that must lock or add up (bookings, stock, fines, approvals, reports).
- Agentic AI: unstructured input (chat, photos, free-form documents), high volume, replies needed outside working hours, or judgment calls an admin makes today.
- An agent that needs live data sits on top of a web app, so the web app comes first in the build order.
- Never recommend an agent for volume a person handles in minutes a day (such as 20 documents a month).
- When the user wants to show an agent but its saving rests on one unmeasured assumption, keep it, and add a measurement gate to the build order (for example "build after one month of chat logs shows at least 10 lost bookings").

### Money

- **No build cost, no maintenance fee, no developer labour, no payback.** The developer builds and maintains the project. `simulate.py` warns if any of these appear.
- **Running cost** is infrastructure and third-party services only: server, database, domain, LLM API, WhatsApp API, payment fees. Include every fee the design creates, and when one fee dominates, compare a cheaper design (for example bank transfer with a unique code instead of a QRIS fee on every booking).
- **Staff time** is the main saving for most projects: hours freed × what the business pays per hour. Show it next to money, never mixed in, and state that it becomes money only when the business avoids a hire, cuts a shift, or uses the hours for paid work.
- **Growth scenario:** `simulate.py` repeats the result at the business's growth factor (default 2x, the developer may pick another) and turns freed hours into people the business does not need to hire. That hire avoided is where staff time becomes real money.
- Show where every figure comes from: quantity × rate × frequency. Tag every input: (A) assumption, (S) sourced with an inline link and year, (S: pemilik) from the owner, (A/S) built from both. A figure derived from a source by your own ratio (for example "one tenth of the ACFE median") is (A).
- Count lost sales of goods at margin, not price. For rentals and services with almost no variable cost (a court hour, a laptop day), the price is close enough to the margin; say so. Count revenue without sales tax, and if you cannot tell whether local prices include a regional tax, state your assumption (A). Improvements are rarely 100%: state the rate and one concrete reason it is not higher.
- Run `scripts/simulate.py` with `calc` and `limit` filled in, and paste its output verbatim. Fix every warning until it exits with code 0.

### Research

- Keep it lean: 3 to 5 focused searches in prediction mode, 1 to 3 when the user gives figures. Opening a page to verify a figure you will cite does not count as a search, but open only pages you expect to cite. Always cover the local wage, the core price, the common problems of the niche, the ready-made alternative, and the fees of the tools the solution uses. See `references/research.md`.
- Link to the page that holds the figure, not the site's home page. If you cannot open it, use another page with the same figure or keep it (A).
- When the official price is not published (a vendor that hides its pricing, a rate card only in a PDF), use the best third-party figure, tag it (A/S), and name the kind of source (reseller, aggregator, competitor blog) next to it.
- Problem frequencies (how often a double booking happens) are almost never published. Assume them conservatively, tag (A), and list the sensitive ones at the end.

### Writing

- Label a predicted or fictional business clearly at the top. It protects the developer from looking like they invented a client.
- Technical terms are welcome, since the reader may be a developer, but give each one a short plain explanation the first time.
- Get straight to the point. No stories, scenes, hypothetical customers, or "a day at the business" paragraphs anywhere.
- Tables, short labels, and Mermaid `flowchart` diagrams carry the message. No filler, no buzzwords, no em dashes. Bold only the impact numbers, callout prefixes, and totals.
- Everything must render on GitHub: Mermaid `flowchart` only, no `xychart-beta`, no HTML.

## Workflow

### Start

Missing information comes in two kinds, and only one of them can be predicted:

- **About the business** (size, customers, prices, tools, problems): research can fill these in. When the user says "prediksi", "prediksi aja", or "terserah" about the business, do not ask about it.
- **About the developer** (what they want to show and how they build): no research can answer these. Ask for them even in prediction mode, unless the user already answered or explicitly said "terserah" or "langsung aja" about them too.

Before any research, send one short message with only the questions that are still open, at most four, each with two or three example answers. Say which default you will use if the answer is "terserah", so the user can reply with one word:

1. **What to show** (developer, always ask if missing): web app, AI agent, or both. Default: decide per problem, which usually ends with both.
2. **Stack** (developer, optional): for example Laravel, Next.js, or Django, plus the LLM or WhatsApp provider if an agent is involved. Default: generic names in the build section.
3. **Starting point** (ask only if unclear): paper, Excel, and WhatsApp, or a web app the business already has. Default: conventional tools.
4. **Business details** (ask only when the user is filling in the business): business type and city, customer segments, scale, and problems they already suspect. In prediction mode, skip this and predict.

Treat what the user already said as answered and build on it. For example "laptop rental in Bandung, B2B and B2C, mostly B2B with long and short contracts, predict it" answers business type, city, segments, and the fill-in choice; the message then asks only questions 1 and 2. Then stop and wait for the reply before researching or writing.

Skip the message entirely only when every developer question is answered or waived.

### Fill in or predict

- **The user fills it in:** use their numbers and tag them (S: pemilik). Predict missing items and say which in the opening line.
- **Claude predicts:** research first, keep every business detail the user gave (segments, focus, contract types), pick a realistic operator size for that city and say why in one line, and fill the remaining business gaps without asking. Open with one line saying the business is predicted from public data and which kinds of figures are sourced (for example wage, prices, tool fees) and which are assumed (problem frequencies).

### Stages

Run all stages without stopping unless the user asks to review one:

1. **Business profile.** A fact table and a records table (what is recorded per area, where, how many, added per month). See `references/business-profile.md`.
2. **Problems.** A before and after table by operational area, the problems that survive the relevance test and Stage 0 with their monthly cost, plus `Cukup Excel/SOP` and `Di luar ranah aplikasi`. See `references/workflow-problems.md`.
3. **Solution decision.** Per problem: Excel/SOP, web app, or agentic AI, with the reason, and the ready-made comparison. See `references/solutions.md`.
4. **What gets built.** Build order, use case diagram, MVP features, user flow, core data tables, and a small architecture diagram. See `references/solutions.md`.
5. **Impact.** The impact table and phase table, then the `scripts/simulate.py` output verbatim. See `references/simulation.md`.
6. **Assumptions and sources.** Sensitive assumptions and a source table. See `references/research.md`.

## Output

Write one Markdown file for the project repo, `docs/CASE-STUDY.md` unless the user names another path, following `references/output-template.md`. After writing it, give the developer a three to five line README block that links to it.

If the user asks for a presentation of the case study, read `references/deck.md` and build it after the Markdown file. The deck follows antislop rules for copy, visual design, and data; those rules apply to the deck only, not to the project's code.

`examples/laptopku-rental.md` is the finished example, with `examples/laptopku-rental.pptx` and `.pdf` as its deck.

Before handing over, check:

- The file opens with the title, one sentence on what the project does (no numbers), and the fictional or real label. The impact (impact table and phase table with money, hours, and a 2 to 6 word status) comes after the solution and build sections. No targets or KPIs anywhere. All numbers match the `simulate.py` output.
- Every problem belongs to an operational area, passes the app relevance test, and survived Stage 0, no Stage-0 SOP fixes a problem that is still counted, and every lost-demand loss happens where capacity was idle.
- The ready-made alternative is named with a price and a concrete gap.
- The use case diagram covers every built feature, marks later-phase use cases, and has no use case without a feature.
- Each problem has one solution type with a reason, and the agent's running cost is compared with what it saves.
- No build cost, maintenance, developer labour, or payback anywhere in the file.
- Every (S) and (A/S) input has a link to the data page and a year, and appears in the source table.
- `simulate.py` exited with code 0 and its output is pasted unchanged.
- The business is labelled as predicted, fictional, or real.
