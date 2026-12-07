# Stage 2: problems

Find problems by walking the business cycle, not by listing features. Then filter out what free tools, SOPs, or outside risks own, and check that every surviving loss is real.

## Walk the cycle

Follow one full cycle (for a rental: enquiry → booking → handover → return → billing → daily recap) and ask at each step:

1. Who does it, with which tool?
2. What breaks at real volume or when several people work at once?
3. How often, and what does one occurrence cost in money or minutes?

## Where conventional tools break

Use this as a prompt, and keep only gaps that fit the business's actual scale.

| Starting point | Typical gap | Usually solved by |
|---|---|---|
| Paper, Excel, WhatsApp | Several staff book the same item at once (double booking) | Web app |
| Paper, Excel, WhatsApp | Fines, extensions, or extra charges not billed because nobody tracks the time | Web app |
| Paper, Excel, WhatsApp | Hours spent copying chats into the Sheet and matching bank transfers | Web app |
| Paper, Excel, WhatsApp | Edits and discounts with no trail or approval | Web app |
| Any | Many repeated chats about stock, price, and terms | Agentic AI |
| Any | Enquiries outside working hours lost while stock is idle | Agentic AI |
| Any | Free-form documents or photos read and typed in by hand at high volume | Agentic AI |
| Existing web app | Staff still answer customers by hand using data the app already has | Agentic AI |
| Existing web app | Staff still decide routine cases (approve, assign, follow up) by reading records | Agentic AI |

## Stage-0 filter

Test every problem against a disciplined Google Sheet (`XLOOKUP`, `SUMIF`, conditional formatting), a Google Form with required uploads, and a basic SOP, all at zero cost.

| Result | Examples | Action |
|---|---|---|
| Stage 0 solves 70% or more | Handover photos (Form with 3 required photos), service reminders (`=TODAY()-date`), deposit rules, one admin keeping a booking sheet | List under `Cukup Excel/SOP`. Not built, not simulated. |
| Partial fix | A fine formula in the Sheet catches most late fees, but shift changes still lose some | Deduct the Stage-0 share in `calc`, simulate only the residual. |
| Needs software | Locking bookings across several staff, automatic charges from recorded times, replies at volume or at night | Keep and simulate. |
| Exists with any tool | Theft, weak demand, prices above market, supplier delays | List under `Di luar ranah aplikasi`. |

## Logic checks

Run these before any number goes into the simulation. A reviewer who knows the business will look for exactly these.

- **Consistency:** no SOP listed under `Cukup Excel/SOP` may fix a problem that is still counted. If "require a deposit" is listed, ghost bookings cannot also be a loss.
- **Displaced demand:** a held, double-booked, or cancelled slot costs money only when someone else wanted it or a paid substitute was needed. Check utilisation: at 35% occupancy, a held slot rarely blocks anyone.
- **Idle capacity:** lost demand (an unanswered enquiry) counts only when the item was free at that time.
- **No double counting:** if two problems share one cause (for example chat copying and chat answering), split the minutes or cases so each is counted once.
- **Earlier phases first:** a later phase's loss is what remains after the earlier phases and Stage 0. If the phase-1 booking page is public, some night customers book there without the agent; count only those who would not.
- **Discounts versus theft:** discounts or free hours given without approval are a `cost` the app can stop. Cash taken from the till is theft and stays under `Di luar ranah aplikasi`.
- **Real source of the loss:** a benchmark such as the ACFE Report to the Nations covers fraud of every kind. A slice of it (for example 0,5% of revenue) is your assumption, tagged (A), and excludes theft.

## Workflow diagram

One Mermaid `flowchart LR` of the cycle, showing where today's tools break and what the new system changes. Keep node labels short (3 to 6 words), always in double quotes, with no HTML or raw `>` inside.

```mermaid
flowchart LR
    subgraph Now["Sekarang: WA + Google Sheet"]
        N1["Chat masuk: malam tak dibalas"] --> N2["Salin ke Sheet: bentrok jadwal"]
        N2 --> N3["Kembali telat: denda terlewat"]
    end
    subgraph New["Sesudah: web app + agen AI"]
        T1["Agen AI balas 24 jam"] --> T2["Kalender kunci nomor seri"]
        T2 --> T3["Denda dihitung otomatis"]
    end
    Now ==> New
```

## Rank the problems

List the surviving problems from largest to smallest monthly loss (keep 3 to 6), using the same names in every later section. Put the `Cukup Excel/SOP` and `Di luar ranah aplikasi` callouts right under the list.
