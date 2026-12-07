# Deck (only when the user asks for one)

Turn a finished case study into a presentation. This file applies to decks only: copy, visual design, accessibility, and how data is shown on slides. It does not apply to the code the developer writes for the project.

The rules below come from the antislop filter (copywriting, human, UI). If the antislop skills are installed, load them too; this file is the deck-specific summary.

The case study Markdown stays the source of truth. Every number on a slide comes from it or from the `simulate.py` output. A deck never introduces a new number.

## Tools and files

- Use whatever deck tool the session has: the DeckCraft MCP, a pptx skill, or a slides artifact type.
- Save the deck next to the case study (for example `docs/CASE-STUDY.pptx`) and export a PDF beside it. The PDF keeps fonts that the viewer's machine may not have.
- Set the proofing language of all text to the deck's language (for example `id-ID` for Indonesian; in DeckCraft, `format.languageAll`). Otherwise PowerPoint underlines every word as a spelling error.
- Check that the fonts you pick actually render in the tool. A renderer that lacks a font falls back silently, and the rendered check then no longer matches the file.

## Direction before building

- If the user has not said how the deck should feel, ask one question: calm and report-like, or bold and lively. Do not ask more than that.
- Write one Design Read line before the first slide, and keep it in the final message:
  `Reading this as: portfolio case-study deck for <readers>, in a <visual language> style, dial ENERGY <1-3> / RHYTHM <1-3> / MOTION <1-3>.`
- A case-study deck defaults to MOTION 1: no slide transitions or entrance animations unless they explain something.

## Slide order

One slide per section of the case study. Merge slides for a small project; never pad.

| No | Slide | What it shows |
|---:|---|---|
| 1 | Title | Business name, what the project does, and the label "fictional case study" with city and size |
| 2 | The business | The fact table and the records table |
| 3 | Problems by area | Before and after table: area, today, what breaks as it grows, after |
| 4 | Cost per problem | Monthly cost per problem as bars drawn to scale, title phrased as the question the bars answer |
| 5 | What is not built | `Cukup Excel/SOP` and `Di luar ranah aplikasi`, side by side |
| 6 | Solution decision | Per problem: web app or agentic AI, and why not the other |
| 7 | Use case | Actors and what each does in the system, later-phase use cases marked |
| 8 | What gets built | Architecture diagram and the core data tables |
| 9 | Impact | Only after the solution: one big number (usually staff hours) and two or three supporting numbers: money saved, running cost, net, and the people not hired at the growth factor |
| 10 | Web app versus agent | The two nets side by side; say plainly if the agent does not cover its running cost |
| 11 | Build order | Phase, what is built, money saved, staff hours, status. No targets |
| 12 | Assumptions | The sensitive assumptions and what happens if each changes |
| 13 | Sources | Every sourced figure with publisher, date, and URL |

## Visual rules

- **Palette:** a neutral background set explicitly, an ink color for text, and one accent. That is the whole palette (2 core colors + 1 accent). No gradients, glow, glassmorphism, or drop shadows.
- **One accent, used once per slide,** on that slide's focal point (the key number, or the one surprising result). An accent everywhere is no accent.
- **Contrast:** compute every text and background pair, muted labels included: at least 4.5:1 for normal text, 3:1 for text 18 pt and larger. Use the antislop contrast checker if available, otherwise the WCAG formula. Never eyeball grey on grey.
- **Typography:** one heading face and one body face, each with a one-line reason (for example: a serif for headings because the deck should read like a report, not a product launch). Monospace only for code identifiers such as table and column names.
- **One focal point per slide.** The title states the takeaway or the question the slide answers. A chart slide puts its question in the title.
- **One identity motif,** repeated on every slide (for example a short accent rule above a small section label). No colored left stripes on cards, no capsule badges, no eyebrow pill above the title, no generic icons, no stock illustrations, no emoji.
- **Grid:** consistent outer margins (64 pt on a 960 × 540 slide) and one shared left edge. Set text box insets to zero so text lines up with tables and rules.
- **Vary composition by content:** a big number, a table, bars, a two-column comparison, a diagram. Not the same title + card grid on every slide.
- **Use case slide:** a thin system-boundary rectangle with the system name, use cases as ellipses inside it, actors as outlined labels outside it (customer-facing on the left, staff and scheduled jobs on the right), plain association lines without arrows. A later-phase use case gets a dashed outline and "(fase N)" in its label, never color alone.
- **Footer** on every slide except the title: business name, "studi kasus fiktif" (or the real-business label), and the slide number.

## Showing data

- Use the numbers exactly as `simulate.py` printed them.
- Prefer one big number with two or three supporting numbers over a row of equal stat cards.
- Bars are drawn to scale and labeled with their value. Staff time and money are told apart by a text label ("waktu staf, setara gaji"), not by color alone.
- Negative results carry a minus sign and a word ("rugi"), not only a red color.
- Tables keep only the columns that support the decision (what, how much, status). Muted header, thin rules, no zebra fills, no row menus.
- No targets or KPIs ("target 3 bulan", "minimal 85%"). A phase is built now, built after another phase, or held with its condition.
- Assumed numbers stay marked as assumptions; the assumptions and sources slides are not optional.

## Copy

- Reply language: the user's. Slide titles 8 words or fewer, body text at most two lines per item.
- No em dashes. No buzzwords (seamless, revolutionary, powerful, cutting-edge, next generation, AI-powered). No "Key takeaways" or "Final thoughts" titles, no colon-reveal titles, no exclamation marks, no rule-of-three padding.
- Sentence case for titles and list items. Name the actor in each sentence ("admin menyalin chat", not "chat disalin").
- No stories or scenes: no hypothetical customers, no "a day at" text. State facts.
- Say the uncomfortable result plainly, for example "Agen AI belum menutup biaya jalannya sendiri".

## Check before delivering

Render every slide and look at it. Then report a pass or fail line for each item:

- No text overflows or clips, and no single orphan word wraps onto its own line.
- Every text box, table, and rule shares the left edge.
- Every text pair passes the computed contrast check.
- The accent appears at one focal point per slide.
- Every number matches the case study and `simulate.py` output.
- Footer and fictional label are on every slide after the title.
- No em dashes, no buzzwords, no decorative icons or badges.
- Proofing language set to the deck's language.
- PPTX saved and PDF exported next to the case study.
