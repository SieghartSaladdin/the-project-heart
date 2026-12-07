#!/usr/bin/env python3
"""Monthly savings simulation for project-heart.

Usage:
    python3 simulate.py inputs.json

Prints Markdown with ### headings, ready to paste under the simulation
section of the case study. Warnings go to stderr and make the exit code 1.

The developer builds the project, so there is no build cost, no
maintenance fee, and no payback. The script compares what the business
loses each month before and after, minus the running cost of the
infrastructure and third-party services the solution needs.

Input JSON (amounts in one unit, for example millions of rupiah):
{
  "lang": "id",              # "id" or "en": language of the printed labels
  "currency": "Rp",
  "unit": "jt",              # printed after amounts
  "decimal": ",",            # decimal separator in the output
  "phases": [                # optional build order (MVP first)
    {"phase": 1, "name": "MVP booking dan serah terima"}
  ],
  "growth": 2,               # optional, default 2: the "business at N times its size" scenario
  "opex_breakdown": [        # running cost per month: servers, APIs, fees
    {"item": "Server", "calc": "VPS + backup (A)", "value": 0.45,
     "phase": 1, "solution": "webapp"},
    {"item": "LLM API", "value": 0.27, "solution": "agent",
     "scales": true},        # grows with volume in the growth scenario
    {"item": "WhatsApp API", "value": 0.62, "solution": "agent",
     "growth_value": 1.61}   # exact value at growth (for free tiers and steps)
  ],
  "items": [
    {
      "problem": "Double booking",
      "feature": "Kalender per nomor seri dengan kunci jadwal",
      "solution": "webapp",  # "webapp" or "agent"
      "type": "cost",        # "revenue", "cost", or "capacity"
      "before": 2.8,
      "rate": 0.85,          # or "after": the monthly loss that remains
      "phase": 1,
      "hours": 40,           # capacity items only: staff hours per month before
      "calc": "8 kasus/bln (A) × Rp350 rb unit pengganti (A)",
      "limit": "85%; penyewa telat kembali tetap bisa menggeser jadwal"
    }
  ]
}

"type": "revenue" is money not earned or not collected (for goods, count
the margin, not the selling price); "cost" is money spent or lost;
"capacity" is staff time freed, valued at what the business pays for it.
Staff time is shown next to cash, never mixed into it, because it only
becomes money when the business avoids a hire, cuts a shift, or uses the
hours for paid work.

The growth scenario multiplies every problem (volume grows, so do the
losses and the hours) and every running cost marked "scales"; a cost with
"growth_value" uses that value; any other cost stays fixed. Freed hours are
also shown as people (173 working hours a month each), the hire the
business avoids at that size.
"""

import json
import sys
from decimal import Decimal, ROUND_HALF_UP

LABELS = {
    "id": {
        "basis_title": "Dasar hitungan dan batas perbaikan",
        "basis_calc": "Rumus sebelum",
        "basis_limit": "Batas perbaikan realistis",
        "per_problem": "Ringkasan per masalah",
        "problem": "Masalah", "feature": "Fitur", "solution": "Solusi", "effect": "Dampak",
        "before": "Rugi sebelum", "after": "Rugi sesudah", "gain": "Hemat", "cut": "Turun",
        "revenue": "Pendapatan naik", "cost": "Biaya turun", "capacity": "Waktu staf",
        "webapp": "Web app", "agent": "Agen AI",
        "capacity_note": "Angka dalam kurung adalah waktu staf yang terbebas, dihitung setara gaji. Angka itu baru jadi uang kalau bisnis tidak perlu menambah orang, bisa mengurangi shift, atau memakai jamnya untuk pekerjaan yang menghasilkan.",
        "opex_title": "Biaya jalan per bulan",
        "opex_note": "Hanya infrastruktur dan layanan pihak ketiga. Biaya bangun dan perawatan tidak dihitung karena dikerjakan developer sendiri.",
        "item": "Komponen", "calc": "Hitungan", "total": "Total", "phase": "Fase",
        "totals": "Total per bulan",
        "loss_before": "Kerugian sebelum", "loss_after": "Kerugian sesudah",
        "cash_gain": "Uang yang diselamatkan (biaya turun + pendapatan naik)",
        "staff_gain": "Waktu staf terbebas, setara gaji",
        "staff_hours": "{h} jam/bulan",
        "opex": "Biaya jalan",
        "net_cash": "Hemat bersih (uang saja)",
        "net_all": "Hemat bersih (uang + waktu staf)",
        "by_solution": "Perbandingan web app dan agen AI",
        "s_problems": "Jumlah masalah", "s_cash": "Uang diselamatkan", "s_staff": "Waktu staf",
        "s_net_cash": "Bersih (uang)", "s_net_all": "Bersih (uang + waktu staf)",
        "sol_negative": "{sol} belum menutup biaya jalannya sendiri ({net}/bulan bahkan setelah waktu staf dihitung), jadi bagian ini perlu volume lebih besar atau dibuang dari cakupan.",
        "sol_staff_only": "{sol} hanya untung kalau waktu staf dihitung ({net_cash}/bulan dari uang saja), jadi manfaatnya bergantung pada apakah jam yang terbebas benar-benar dipakai.",
        "growth_title": "Saat bisnis {g} kali lebih besar",
        "now": "Sekarang", "at_growth": "Di {g}x skala",
        "g_hours": "Jam staf terbebas per bulan", "g_people": "Setara orang (173 jam/bulan)",
        "g_cash": "Uang diselamatkan", "g_staff": "Waktu staf, setara gaji",
        "growth_note": "Di {g}x skala, pekerjaan yang diambil alih aplikasi setara {people} orang ({staff}/bulan). Tanpa aplikasi, bisnis perlu merekrut sebanyak itu; dengan aplikasi, rekrutmen itu tidak perlu, dan di titik itu waktu staf benar-benar jadi uang.",
        "phases_title": "Hasil per fase (kumulatif)",
        "until_phase": "Sampai fase", "phase_added_cash": "Tambahan fase ini (uang)", "phase_added": "Tambahan fase ini (uang + waktu staf)",
        "phase_weak": "Fase {k} menambah {added}/bulan (uang + waktu staf), jadi fase ini sebaiknya ditunda sampai volumenya naik.",
        "per_month": "/bulan",
        "summary_cash": "Dengan cakupan penuh, bisnis menghemat {cash}/bulan dalam bentuk uang (sekitar {year}/tahun) setelah biaya jalan, ditambah waktu staf setara {staff}/bulan.",
        "summary_cash_only": "Dengan cakupan penuh, bisnis menghemat {cash}/bulan dalam bentuk uang (sekitar {year}/tahun) setelah biaya jalan.",
        "summary_staff": "Dengan cakupan penuh, biaya jalan lebih besar dari uang yang diselamatkan ({cash}/bulan), tapi bisnis menghemat {all}/bulan kalau waktu staf yang terbebas ikut dihitung.",
        "summary_none": "Dengan cakupan penuh, biaya jalan lebih besar dari semua penghematan ({all}/bulan), jadi cakupan ini belum layak.",
    },
    "en": {
        "basis_title": "Calculation basis and improvement caps",
        "basis_calc": "Before formula",
        "basis_limit": "Realistic cap",
        "per_problem": "Summary per problem",
        "problem": "Problem", "feature": "Feature", "solution": "Solution", "effect": "Effect",
        "before": "Loss before", "after": "Loss after", "gain": "Saved", "cut": "Cut",
        "revenue": "Higher revenue", "cost": "Lower cost", "capacity": "Staff time",
        "webapp": "Web app", "agent": "AI agent",
        "capacity_note": "Figures in brackets are freed staff time, valued at wage cost. They only become money when the business avoids a hire, cuts a shift, or uses the hours for paid work.",
        "opex_title": "Running cost per month",
        "opex_note": "Infrastructure and third-party services only. Build and maintenance are not counted because the developer does them.",
        "item": "Item", "calc": "Calculation", "total": "Total", "phase": "Phase",
        "totals": "Monthly totals",
        "loss_before": "Loss before", "loss_after": "Loss after",
        "cash_gain": "Money saved (lower cost + higher revenue)",
        "staff_gain": "Freed staff time, at wage cost",
        "staff_hours": "{h} hours/month",
        "opex": "Running cost",
        "net_cash": "Net saving (money only)",
        "net_all": "Net saving (money + staff time)",
        "by_solution": "Web app versus AI agent",
        "s_problems": "Problems", "s_cash": "Money saved", "s_staff": "Staff time",
        "s_net_cash": "Net (money)", "s_net_all": "Net (money + staff time)",
        "sol_negative": "{sol} does not cover its own running cost ({net}/month even with staff time), so it needs more volume or should leave the scope.",
        "sol_staff_only": "{sol} only pays off when staff time counts ({net_cash}/month in money alone), so its value depends on the freed hours being used.",
        "growth_title": "When the business is {g} times larger",
        "now": "Now", "at_growth": "At {g}x scale",
        "g_hours": "Staff hours freed per month", "g_people": "People equivalent (173 h/month)",
        "g_cash": "Money saved", "g_staff": "Staff time, at wage cost",
        "growth_note": "At {g}x scale, the work the app takes over equals {people} people ({staff}/month). Without the app the business would hire that many; with it, that hire is avoided, and at that point staff time becomes real money.",
        "phases_title": "Result per phase (cumulative)",
        "until_phase": "Up to phase", "phase_added_cash": "Added by this phase (money)", "phase_added": "Added by this phase (money + staff time)",
        "phase_weak": "Phase {k} adds {added}/month (money + staff time), so it should wait until volume grows.",
        "per_month": "/month",
        "summary_cash": "At full scope, the business saves {cash}/month in money (about {year}/year) after running costs, plus staff time worth {staff}/month.",
        "summary_cash_only": "At full scope, the business saves {cash}/month in money (about {year}/year) after running costs.",
        "summary_staff": "At full scope, running costs exceed the money saved ({cash}/month), but the business saves {all}/month once freed staff time counts.",
        "summary_none": "At full scope, running costs exceed every saving ({all}/month), so this scope does not work yet.",
    },
}

TYPES = ("revenue", "cost", "capacity")
SOLUTIONS = ("webapp", "agent")


def r2(value):
    """Round half up to 2 decimals, so 2,625 becomes 2,63 as people expect."""
    return float(Decimal(str(value)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))


def bar(ratio, width=10):
    clamped = max(0.0, min(1.0, ratio))
    pct = int(clamped * 100 + 0.5)
    filled = int(pct / 100 * width + 0.5)
    if pct > 0 and filled == 0:
        filled = 1
    return "█" * filled + "░" * (width - filled) + f" {pct}%"


def fmt(value, cfg, sign=False, money=True, digits=2):
    value = round(float(value), digits)
    if value == 0 and money:
        return "0"
    text = f"{abs(value):,.{digits}f}"
    text = text.replace(",", "\0").replace(".", cfg["decimal"])
    text = text.replace("\0", "." if cfg["decimal"] == "," else ",")
    if money:
        text = f"{cfg['currency']}{text} {cfg['unit']}".strip()
    if value < 0:
        return "−" + text
    if sign and value > 0:
        return "+" + text
    return text


def hours_text(value, cfg, L):
    return L["staff_hours"].format(h=fmt(value, cfg, money=False, digits=0))


def main(path):
    with open(path, encoding="utf-8") as fh:
        data = json.load(fh)

    cfg = {
        "currency": data.get("currency", "Rp"),
        "unit": data.get("unit", "jt"),
        "decimal": data.get("decimal", ","),
    }
    L = LABELS.get(data.get("lang", "id"), LABELS["id"])
    h = "#" * int(data.get("heading_level", 3))
    phases = sorted(data.get("phases") or [], key=lambda p: p["phase"])
    phase_ids = {p["phase"] for p in phases}
    has_phase = bool(phases)
    warnings = []

    if "build_cost" in data or any("build_cost" in p for p in phases):
        warnings.append("build_cost is not counted in project-heart: the developer builds the project, so remove it")

    rows = []
    for item in data["items"]:
        name = item.get("problem", "?")
        kind = item.get("type")
        sol = item.get("solution", "webapp")
        if kind not in TYPES:
            warnings.append(f"'{name}': type must be one of {', '.join(TYPES)}")
            continue
        if sol not in SOLUTIONS:
            warnings.append(f"'{name}': solution must be one of {', '.join(SOLUTIONS)}")
            continue
        if has_phase and item.get("phase", 1) not in phase_ids:
            warnings.append(f"'{name}': phase {item.get('phase')} is not defined in phases")
        before = float(item["before"])
        if before < 0:
            warnings.append(f"'{name}': before loss cannot be negative")
        if "rate" in item:
            rate = float(item["rate"])
            if not 0 <= rate <= 1:
                warnings.append(f"'{name}': rate must be between 0 and 1")
            after = r2(before * (1 - rate))
        elif "after" in item:
            after = float(item["after"])
            if after < 0:
                warnings.append(f"'{name}': after loss cannot be negative")
        else:
            warnings.append(f"'{name}': give either 'after' or 'rate'")
            continue
        if after > before:
            warnings.append(f"'{name}': loss after is larger than loss before")
        if "hours" in item and kind != "capacity":
            warnings.append(f"'{name}': hours only applies to capacity items")
        gain = r2(before - after)
        ratio = (gain / before) if before > 0 else 0.0
        freed_hours = float(item.get("hours", 0)) * ratio if kind == "capacity" else 0.0
        rows.append({"item": item, "sol": sol, "kind": kind, "before": before,
                     "after": after, "gain": gain, "ratio": ratio, "hours": freed_hours})

    breakdown = data.get("opex_breakdown") or []
    for b in breakdown:
        label = b.get("item", "?")
        if float(b["value"]) < 0:
            warnings.append(f"opex '{label}': value cannot be negative")
        if has_phase and b.get("phase", 1) not in phase_ids:
            warnings.append(f"opex '{label}': phase {b.get('phase')} is not defined in phases")
        if b.get("solution", "webapp") not in SOLUTIONS:
            warnings.append(f"opex '{label}': solution must be one of {', '.join(SOLUTIONS)}")
        if any(word in label.lower() for word in ("maintenance", "perawatan", "jasa", "build", "bangun")):
            warnings.append(f"opex '{label}': developer labour is not a running cost, keep only infrastructure and third-party fees")
    opex = round(sum(float(b["value"]) for b in breakdown), 4)
    growth = float(data.get("growth", 2))
    if growth <= 1:
        warnings.append("growth must be larger than 1")

    def opex_at_growth(b):
        if "growth_value" in b:
            return float(b["growth_value"])
        if b.get("scales"):
            return float(b["value"]) * growth
        return float(b["value"])
    if "opex_monthly" in data and abs(float(data["opex_monthly"]) - opex) > 0.005:
        warnings.append(f"opex_monthly {data['opex_monthly']} differs from the breakdown total {opex}")

    def money_gain(selected):
        return sum(r["gain"] for r in selected if r["kind"] != "capacity")

    def staff_gain(selected):
        return sum(r["gain"] for r in selected if r["kind"] == "capacity")

    def opex_of(pred):
        return sum(float(b["value"]) for b in breakdown if pred(b))

    out = []

    if any(r["item"].get("calc") or r["item"].get("limit") for r in rows):
        out.append(f"{h} {L['basis_title']}\n")
        out.append(f"| {L['problem']} | {L['basis_calc']} | {L['basis_limit']} |")
        out.append("|---|---|---|")
        for r in rows:
            out.append(f"| {r['item']['problem']} | {r['item'].get('calc', '')} | {r['item'].get('limit', '')} |")
        out.append("")

    out.append(f"{h} {L['per_problem']}\n")
    pcol = f" {L['phase']} |" if has_phase else ""
    out.append(f"| {L['problem']} | {L['feature']} | {L['solution']} |{pcol} {L['effect']} | {L['before']} | {L['after']} | {L['gain']} | {L['cut']} |")
    out.append("|---|---|---|" + ("---:|" if has_phase else "") + "---|---:|---:|---:|---|")
    for r in rows:
        item = r["item"]
        pval = f" {item.get('phase', 1)} |" if has_phase else ""
        gain_text = fmt(r["gain"], cfg, sign=True)
        if r["kind"] == "capacity":
            gain_text = f"({gain_text})"
        out.append(
            f"| {item['problem']} | {item.get('feature', '')} | {L[r['sol']]} |{pval} {L[r['kind']]} | "
            f"{fmt(-r['before'], cfg)} | {fmt(-r['after'], cfg)} | {gain_text} | {bar(r['ratio'])} |"
        )
    if any(r["kind"] == "capacity" for r in rows):
        out.append("\n" + L["capacity_note"])

    if breakdown:
        out.append(f"\n{h} {L['opex_title']}\n")
        out.append(L["opex_note"] + "\n")
        pcol = f" {L['phase']} |" if has_phase else ""
        out.append(f"| {L['item']} | {L['solution']} |{pcol} {L['calc']} | {cfg['currency']}{L['per_month']} |")
        out.append("|---|---|" + ("---:|" if has_phase else "") + "---|---:|")
        for b in breakdown:
            pval = f" {b.get('phase', 1)} |" if has_phase else ""
            out.append(f"| {b['item']} | {L[b.get('solution', 'webapp')]} |{pval} {b.get('calc', '')} | {fmt(b['value'], cfg)} |")
        empty = " |" if has_phase else ""
        out.append(f"| **{L['total']}** | |{empty} | **{fmt(opex, cfg)}** |")

    loss_before = sum(r["before"] for r in rows)
    loss_after = sum(r["after"] for r in rows)
    cash = money_gain(rows)
    staff = staff_gain(rows)
    hours = sum(r["hours"] for r in rows)
    net_cash = cash - opex
    net_all = cash + staff - opex

    out.append(f"\n{h} {L['totals']}\n")
    out.append(f"| | {cfg['currency']}{L['per_month']} |")
    out.append("|---|---:|")
    out.append(f"| {L['loss_before']} | {fmt(-loss_before, cfg)} |")
    out.append(f"| {L['loss_after']} | {fmt(-loss_after, cfg)} |")
    out.append(f"| {L['cash_gain']} | {fmt(cash, cfg, sign=True)} |")
    if staff:
        label = L["staff_gain"] + (f" ({hours_text(hours, cfg, L)})" if hours else "")
        out.append(f"| {label} | ({fmt(staff, cfg, sign=True)}) |")
    out.append(f"| {L['opex']} | {fmt(-opex, cfg)} |")
    out.append(f"| **{L['net_cash']}** | **{fmt(net_cash, cfg, sign=True)}** |")
    if staff:
        out.append(f"| **{L['net_all']}** | **{fmt(net_all, cfg, sign=True)}** |")

    used = [s for s in SOLUTIONS if any(r["sol"] == s for r in rows)]
    if len(used) > 1:
        out.append(f"\n{h} {L['by_solution']}\n")
        out.append(f"| {L['solution']} | {L['s_problems']} | {L['s_cash']} | {L['s_staff']} | {L['opex']} | {L['s_net_cash']} | {L['s_net_all']} |")
        out.append("|---|---:|---:|---:|---:|---:|---:|")
        notes = []
        for s in used:
            sel = [r for r in rows if r["sol"] == s]
            s_cash, s_staff = money_gain(sel), staff_gain(sel)
            s_opex = opex_of(lambda b, s=s: b.get("solution", "webapp") == s)
            s_net_cash, s_net_all = s_cash - s_opex, s_cash + s_staff - s_opex
            out.append(
                f"| {L[s]} | {len(sel)} | {fmt(s_cash, cfg, sign=True)} | ({fmt(s_staff, cfg, sign=True)}) | "
                f"{fmt(-s_opex, cfg)} | {fmt(s_net_cash, cfg, sign=True)} | {fmt(s_net_all, cfg, sign=True)} |"
            )
            if s_net_all <= 0:
                notes.append(L["sol_negative"].format(sol=L[s], net=fmt(s_net_all, cfg, sign=True)))
            elif s_net_cash <= 0:
                notes.append(L["sol_staff_only"].format(sol=L[s], net_cash=fmt(s_net_cash, cfg, sign=True)))
        if notes:
            out.append("\n" + " ".join(notes))

    if rows and growth > 1:
        g_txt = fmt(growth, cfg, money=False, digits=1).rstrip("0").rstrip(cfg["decimal"])
        g_cash, g_staff = cash * growth, staff * growth
        g_hours = hours * growth
        g_opex = sum(opex_at_growth(b) for b in breakdown)
        out.append(f"\n{h} {L['growth_title'].format(g=g_txt)}\n")
        out.append(f"| | {L['now']} | {L['at_growth'].format(g=g_txt)} |")
        out.append("|---|---:|---:|")
        if hours:
            out.append(f"| {L['g_hours']} | {fmt(hours, cfg, money=False, digits=0)} | {fmt(g_hours, cfg, money=False, digits=0)} |")
            out.append(f"| {L['g_people']} | {fmt(hours / 173, cfg, money=False, digits=1)} | {fmt(g_hours / 173, cfg, money=False, digits=1)} |")
        out.append(f"| {L['g_cash']} | {fmt(cash, cfg, sign=True)} | {fmt(g_cash, cfg, sign=True)} |")
        if staff:
            out.append(f"| {L['g_staff']} | ({fmt(staff, cfg, sign=True)}) | ({fmt(g_staff, cfg, sign=True)}) |")
        out.append(f"| {L['opex']} | {fmt(-opex, cfg)} | {fmt(-g_opex, cfg)} |")
        out.append(f"| **{L['net_cash']}** | **{fmt(net_cash, cfg, sign=True)}** | **{fmt(g_cash - g_opex, cfg, sign=True)}** |")
        if staff:
            out.append(f"| **{L['net_all']}** | **{fmt(net_all, cfg, sign=True)}** | **{fmt(g_cash + g_staff - g_opex, cfg, sign=True)}** |")
        if hours:
            out.append("\n" + L["growth_note"].format(
                g=g_txt, people=fmt(g_hours / 173, cfg, money=False, digits=1), staff=fmt(g_staff, cfg)))

    if len(phases) > 1:
        out.append(f"\n{h} {L['phases_title']}\n")
        out.append(f"| {L['until_phase']} | {L['s_cash']} | {L['s_staff']} | {L['opex']} | {L['s_net_cash']} | {L['s_net_all']} | {L['phase_added_cash']} | {L['phase_added']} |")
        out.append("|---|---:|---:|---:|---:|---:|---:|---:|")
        prev = 0.0
        prev_cash = 0.0
        notes = []
        for p in phases:
            k = p["phase"]
            sel = [r for r in rows if r["item"].get("phase", 1) <= k]
            p_cash, p_staff = money_gain(sel), staff_gain(sel)
            p_opex = opex_of(lambda b, k=k: b.get("phase", 1) <= k)
            p_net_cash, p_net_all = p_cash - p_opex, p_cash + p_staff - p_opex
            added = p_net_all - prev
            added_cash = p_net_cash - prev_cash
            label = f"{k}. {p['name']}" if p.get("name") else str(k)
            out.append(
                f"| {label} | {fmt(p_cash, cfg, sign=True)} | ({fmt(p_staff, cfg, sign=True)}) | {fmt(-p_opex, cfg)} | "
                f"{fmt(p_net_cash, cfg, sign=True)} | {fmt(p_net_all, cfg, sign=True)} | {fmt(added_cash, cfg, sign=True)} | {fmt(added, cfg, sign=True)} |"
            )
            if k != phases[0]["phase"] and added <= 0:
                notes.append(L["phase_weak"].format(k=k, added=fmt(added, cfg, sign=True)))
            prev = p_net_all
            prev_cash = p_net_cash
        if notes:
            out.append("\n" + " ".join(notes))

    if net_cash > 0 and not staff:
        out.append("\n" + L["summary_cash_only"].format(
            cash=fmt(net_cash, cfg, sign=True), year=fmt(net_cash * 12, cfg)))
    elif net_cash > 0:
        out.append("\n" + L["summary_cash"].format(
            cash=fmt(net_cash, cfg, sign=True), year=fmt(net_cash * 12, cfg), staff=fmt(staff, cfg)))
    elif net_all > 0:
        out.append("\n" + L["summary_staff"].format(
            cash=fmt(net_cash, cfg, sign=True), all=fmt(net_all, cfg, sign=True)))
    else:
        out.append("\n" + L["summary_none"].format(all=fmt(net_all, cfg, sign=True)))

    print("\n".join(out))
    for w in warnings:
        print(f"WARNING: {w}", file=sys.stderr)
    return 1 if warnings else 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__, file=sys.stderr)
        sys.exit(2)
    sys.exit(main(sys.argv[1]))
