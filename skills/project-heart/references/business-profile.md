# Stage 1: business profile

Two tables, no prose. The first says what the business is; the second says what it records. Every later figure builds on these volumes, headcount, and prices.

## Fact table

| Parameter | Example (laptop rental) |
|---|---|
| Business and location | Laptop rental for students, events, and offices (Jakarta, 1 store) |
| Customers | Students and events on daily rentals, 8 offices on monthly contracts |
| Assets or stock | 120 laptops (A), 20 of them high-spec |
| Team | 3 admins on 2 shifts, 1 technician (A) |
| Monthly revenue | Rp101,00 jt (A): daily 300 rentals × Rp250 rb = Rp75,00 jt; monthly 40 units × Rp650 rb = Rp26,00 jt |
| Utilisation | 1.800 of 3.600 unit-days rented (50%) (A) |
| Current tools | WhatsApp chat, a shared Google Sheet, manual bank transfer checks |

Keep arithmetic exact (never round `Rp73,50 jt` up to `Rp74 jt`) and tag every input. Add a utilisation row whenever lost demand might be counted later.

## Records table

One row per record the business keeps, grouped by operational area (see `workflow-problems.md`):

| Area | Record | Kept in | Now | Added per month |
|---|---|---|---:|---:|
| Stock and schedule | Units by serial, spec, status | Google Sheet | 120 | 2 |
| Orders and bookings | Bookings and deposits | WhatsApp chat, copied to the Sheet | (A) | 300 |
| Customers and documents | ID cards | Admin phone gallery | (A) | 300 |
| Billing and payments | Transfer proofs | WhatsApp chat | (A) | 300 |
| Condition and service | Handover photos, service notes | Phone gallery, technician's notebook | (A) | 300 |

Tag estimated volumes (A). Leave out records that play no part in any problem.

## Real, predicted, or fictional

- **Real business:** owner figures are tagged (S: pemilik); missing ones are (A).
- **Predicted:** built from lean research (`research.md`), with links for (S) and visible proxy calculations for (A/S). Keep every detail the user gave (segments, focus, contract types).
- **Fictional:** say so in the opening line, and still anchor the wage, market price, and tool fees to public data.

No stories, scenes, or "a day at the business" paragraphs anywhere in the case study.
