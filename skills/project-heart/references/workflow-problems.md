# Stage 2: problems

An app stores, finds, links, locks, and computes records. So find problems in the records the business keeps, not in money leaks or sales stories. Start from the operational areas, list what each area records, and ask what breaks when the business grows.

## 1. Operational areas

Pick the 4 to 6 areas this business actually runs. Most small businesses use some of these:

| Area | Typical records |
|---|---|
| Stock and schedule | Items or units (by serial when they are rented), status, availability by date |
| Orders and bookings | Orders, bookings, deposits, who handled them |
| Customers and documents | Customer data, ID cards, purchase orders, signed handover forms (BAST) |
| Contracts | Contract terms, end dates, units per contract, swaps, extensions |
| Billing and payments | Invoices, payments, transfer proofs, overdue balances |
| Condition and service | Handover photos, damage, service history per unit |
| Reporting and bookkeeping | Daily recap, month-end closing, profit per item |
| Customer questions | Repeated questions about stock, price, and terms |

## 2. Records per area

For each area, fill one row of the records table in the business profile: what is recorded, where it is kept today (paper, Google Sheet, Drive folder, WhatsApp chat, phone gallery), how many exist now, and how many are added per month. These volumes drive every later number.

## 3. Growth test

Ask what breaks first when the business is twice its size (or the growth factor the developer picked). Look for these signs:

- **Two sources of truth:** the same record lives in a chat, a Sheet, and someone's memory, and they disagree.
- **No lock:** several people change the same record at once (two admins promise the same unit).
- **Manual work per record:** every new record means typing, copying, or checking by hand, so hours grow with volume.
- **Search:** finding a document (an ID card, a contract, a BAST) means scrolling a chat or a gallery.
- **Computation by hand:** fines, prorated invoices, and month-end totals are calculated per record.
- **One person as the system:** only the owner or the bookkeeper knows how the numbers fit together.

A problem is the area plus the sign that breaks, stated in one line. For example "Stock and schedule: two admins edit one Sheet, so the same i7 unit is promised twice for a batch order."

## 4. App relevance test

Keep a problem only if the fix is storing, finding, linking, locking, or computing records, or reading free-form input (chat, photos, PDFs). Drop or move these:

- Sales speed, negotiation, pricing, discounts given by people, marketing, and staff discipline: an SOP or a management decision, not an app. List them under `Cukup Excel/SOP` or leave them out.
- Theft, weak demand, prices above market, supplier delays: list under `Di luar ranah aplikasi`.

## 5. Stage-0 filter

Test every kept problem against a disciplined Google Sheet (`XLOOKUP`, `SUMIF`, conditional formatting), a Google Form with required uploads, and a basic SOP, all at zero cost.

| Result | Examples | Action |
|---|---|---|
| Stage 0 solves 70% or more | Handover photos (Form with required photos to Drive), ID cards uploaded through a Form instead of a phone gallery, service reminders (`=TODAY()-date`), one admin keeping a booking sheet, a handful of monthly invoices from a template | List under `Cukup Excel/SOP`. Not built, not simulated. |
| Partial fix | A fine formula in the Sheet catches most late fees, but shift changes still lose some | Deduct the Stage-0 share in `calc`, simulate only the residual. |
| Needs software | Locking units across several staff, charges computed from recorded times, invoices built from contract and swap records, free-form input at volume | Keep and simulate. |

## 6. Check against the niche

Run one search for the common problems of this kind of business with manual tools (for example "masalah usaha rental laptop manual"). The kept problems should match what operators, vendors, and student theses commonly report. A problem nobody reports needs a stronger reason to stay.

## 7. Measuring a problem

- **Staff hours:** minutes per record × records per month, valued at what the business pays per hour. This is the main measure.
- **Money:** only when a record error directly causes it: a fine never billed because the return time was not recorded, a substitute unit rented because the same unit was promised twice, an extension never invoiced because the end date was not tracked.
- **Lost sales** count only when the customer could not get data the business has (availability, price) and the item was idle at that time. Never estimate "clients who left because we were slow".
- **Growth:** the simulation repeats the numbers at the growth factor and shows the freed hours as people the business does not need to hire.

## Logic checks

- **Consistency:** no SOP listed under `Cukup Excel/SOP` may fix a problem that is still counted.
- **Displaced demand:** a double-booked or held item costs money only when someone else wanted it or a paid substitute was needed.
- **No double counting:** if two problems share one cause, split the minutes or cases so each is counted once.
- **Earlier phases first:** a later phase's loss is what remains after the earlier phases and Stage 0.

## Output of this stage

1. The before and after table by area: `Area | Sekarang (manual) | Yang kacau saat tumbuh | Sesudah (web app / agen AI)`, one row per area that has a kept problem. Short phrases, no stories.
2. The kept problems with their monthly cost, largest first, using the same names everywhere after.
3. The `Cukup Excel/SOP` and `Di luar ranah aplikasi` callouts.
