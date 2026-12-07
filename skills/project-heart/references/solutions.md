# Stages 3 and 4: solution decision and what gets built

Decide per problem whether it needs Excel/SOP, a web app, or an agentic AI, then describe what the developer builds. This is the section that shows the developer's judgment, so every choice needs a reason a reader can check.

## Decision criteria

| Choice | Fits when | Does not fit when |
|---|---|---|
| **Excel / SOP** | One person maintains the records, low volume, simple formulas, required photo uploads | Several staff change the same records at once, charges must follow recorded times automatically |
| **Web app** | Structured data with clear rules: bookings, stock, fines, approvals, reports; several users at once; things that must lock or add up | The input is free-form text or images, or the work happens outside working hours |
| **Agentic AI** | Unstructured input (chat, photos, documents), high volume, replies needed 24 hours, routine judgment an admin makes today | Volume a person handles in minutes a day; the answer needs data that no system holds yet |
| **Web app + agent** | The agent needs live data (stock, prices, bookings) to act | The web app part alone already removes the problem |

Rules of thumb:

- An agent that answers from live data needs a web app underneath, so it goes later in the build order.
- An agent's running cost (LLM API, WhatsApp API per message) can exceed what it saves. `simulate.py` shows each solution type's net separately; if the agent only pays off when staff time counts, say so plainly.
- Reading documents that already arrived saves staff time, it does not create revenue.
- When most of an agent's saving rests on one unmeasured assumption (lost night bookings, say), keep the agent in the build order but add a gate: "build after one or two months of logs show at least N cases". This is honest and reads well in a portfolio.

## Decision table

One row per problem, using the exact names from Stage 2:

| Masalah | Solusi | Kenapa bukan opsi lain |
|---|---|---|
| Double booking unit spek tinggi saat stok penuh | Web app | 3 admin di 2 shift mengubah jadwal yang sama; Sheet tidak bisa menolak jadwal bentrok |
| Pesanan hilang dari chat malam saat unit tersedia | Agen AI | Chat datang saat admin pulang; web app saja tetap butuh orang untuk membalas |

## Ready-made alternative

Name the most relevant ready-made software for the niche, its price with a source, and the concrete gap it leaves (for example local payment methods, WhatsApp, or language). If it covers the problems well, say so: an honest "a SaaS would also work, here is why I built it anyway" reads better than a dismissal. Never invent a failed trial to make custom software look necessary.

## What gets built

Write this for a developer reader. Keep it short.

1. **Build order.** A table `Fase | Cakupan`. MVP first (the web app core that the rest depends on), then extensions, then agents. No costs, no targets or KPIs: whether a phase is built now, later, or held is decided in the impact section.
2. **Use case diagram.** Who does what in the system. See "Use case diagram" below.
3. **MVP features.** One line per feature, each tied to a problem by name. A feature with no problem does not go in.
4. **User flow.** The main flow in 4 to 6 numbered steps, from the customer's or admin's point of view.
5. **Core data tables.** The 3 to 6 tables the MVP needs, with their key columns (for example `units(serial, spec, status)`, `bookings(unit_serial, start_at, end_at, status)`).
6. **Architecture.** One small Mermaid `flowchart` showing the web app, database, agent, and outside services (WhatsApp, payment, LLM). Use the developer's stack if they gave one; otherwise name the parts generically.

## Use case diagram

- **Actors:** the people who use the system (customer, admin, owner), the agent when there is one, and scheduled jobs that act on their own (reminders, automatic charges). External services (WhatsApp, payment, LLM) belong in the architecture diagram, not here.
- **Use cases:** short verb phrases from the actor's point of view ("Booking laptop", "Terima pengembalian"), 6 to 12 in total. Every use case traces to a feature in the build order; a use case with no feature does not go in, and a feature that no actor uses is suspect.
- **Phases:** mark use cases from a later phase in the label, for example "(fase 3)", so the reader sees what the MVP covers.
- **Mermaid on GitHub has no use case diagram type,** so draw it as a `flowchart LR`: actors as plain rectangles outside a `subgraph` that stands for the system boundary, use cases as stadium nodes `([...])` inside it, and associations as plain lines `---` without arrows. Put customer-facing actors on the left and staff or scheduled actors on the right to keep lines from crossing.

```mermaid
flowchart LR
    Pelanggan["Pelanggan"]
    Agen["Agen AI"]
    subgraph Sistem["Web app"]
        UC1(["Cek ketersediaan"])
        UC2(["Booking"])
        UC3(["Tanya stok lewat WhatsApp (fase 3)"])
        UC4(["Terima pengembalian"])
        UC5(["Kirim pengingat H-1 (fase 2)"])
    end
    Admin["Admin"]
    Jadwal["Tugas terjadwal"]
    Pelanggan --- UC1
    Pelanggan --- UC2
    Pelanggan --- UC3
    Agen --- UC3
    UC4 --- Admin
    UC5 --- Jadwal
```

Keep "how it works" claims tied to real mechanisms: a database constraint that rejects overlapping bookings, a scheduled job that sends reminders, a webhook that marks a payment paid, an agent that calls a stock-lookup tool. Do not claim things a spreadsheet already does (formulas, date highlighting, form uploads) as web-app features.
