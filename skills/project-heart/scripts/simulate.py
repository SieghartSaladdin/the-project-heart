#!/usr/bin/env python3
"""Totals, scenarios, and payback for a project-heart simulation.

Usage:
    python3 simulate.py inputs.json

Prints Markdown with ### headings, ready to paste under "## 4." of the
output file. Warnings go to stderr and make the exit code 1.

Input JSON (amounts in one unit, for example millions of rupiah):
{
  "lang": "id",              # "id" or "en": language of the printed labels
  "currency": "Rp",
  "unit": "jt",              # printed after amounts
  "decimal": ",",            # decimal separator in the output
  "build_cost": 85,          # one-off cost; 0 for a subscription with no setup fee
  "opex_monthly": 3,         # running cost per month, including any subscription
  "opex_breakdown": [        # optional; printed as a table, and checked against opex_monthly
    {"item": "Server", "calc": "VPS + backup (A)", "value": 0.5}
  ],
  "items": [
    {"problem": "Units stuck in repair", "feature": "Repair ticket with alert",
     "type": "revenue", "before": 5.4, "after": 0},
    {"problem": "Late fees not charged", "feature": "Automatic fees",
     "type": "revenue", "before": 2.5, "rate": 0.7}
  ]
}

Each item is one problem, or one part of a problem. Give either "after"
(the monthly loss that remains) or "rate" (the share of the loss removed,
0 to 1); with "rate", after = before × (1 − rate).
"type" is "revenue" (money not earned or not collected; for goods, count
the margin, not the selling price), "cost" (money spent or lost), or
"capacity" (staff time freed; shown but kept out of the cash total).
A problem with two effects is split into two items.

Optional phases: give items and opex_breakdown entries a "phase" number, and
add "phases": [{"phase": 1, "name": "...", "build_cost": 35}, ...]. The
script then prints a table comparing the result after each phase, so you can
see whether a later phase (for example an AI agent) pays for itself. With
"phases", build_cost is the sum of the phase costs. Entries without a phase
count from phase 1.
"""

import json
import sys

LABELS = {
    "id": {
        "per_problem": "Ringkasan per masalah",
        "problem": "Masalah", "feature": "Solusi", "effect": "Dampak",
        "before": "Rugi sebelum", "after": "Rugi sesudah", "gain": "Untung",
        "revenue": "Pendapatan naik", "cost": "Biaya turun", "capacity": "Waktu staf",
        "opex_title": "Biaya operasional per bulan",
        "item": "Komponen", "calc": "Hitungan", "total": "Total",
        "totals": "Total per bulan",
        "loss_before": "Kerugian sebelum", "loss_after": "Kerugian sesudah",
        "difference": "Selisih",
        "capacity_out": "Dikurangi waktu staf yang terbebas (bukan uang tunai)",
        "cash": "Uang yang benar-benar didapat",
        "opex": "Biaya operasional",
        "net": "Untung bersih",
        "scenarios": "Skenario",
        "scenario": "Skenario", "counts": "Yang dihitung",
        "gain_month": "Untung/bulan", "net_month": "Bersih/bulan",
        "payback": "Balik modal (bulan)", "net_year": "Bersih/tahun",
        "conservative": "Konservatif", "realistic": "Realistis", "full": "Penuh",
        "c_conservative": "Biaya turun saja",
        "c_realistic": "Biaya turun + pendapatan naik",
        "c_full": "Semua, termasuk waktu staf",
        "never": "tidak balik modal", "immediate": "langsung", "under_one": "kurang dari 1",
        "summary": "Biaya awal {build} kembali dalam sekitar {months} bulan (skenario realistis). Setelah itu untung bersih sekitar {year} per tahun.",
        "summary_free": "Tidak ada biaya awal, jadi untung bersih {month} per bulan (sekitar {year} per tahun) langsung terasa sejak bulan pertama (skenario realistis).",
        "no_payback": "Pada skenario realistis untung bersih tidak positif, jadi biaya awal {build} tidak kembali.",
        "conservative_note": "Skenario konservatif hanya menghitung biaya yang turun dan tidak menghitung pendapatan yang naik, jadi skenario ini bisa tidak balik modal walaupun skenario realistis untung.",
        "capacity_note": "Angka dalam kurung adalah waktu staf yang terbebas, bukan uang tunai.",
        "phases_title": "Hasil per fase (kumulatif, skenario realistis)",
        "until_phase": "Sampai fase", "upfront": "Biaya awal", "phase": "Fase",
        "phase_drops": "Fase {k} menurunkan untung bersih dari {a} ke {b} per bulan, jadi fase ini tidak menutup biayanya sendiri.",
        "phase_slower": "Fase {k} sendiri butuh {m} bulan untuk menutup biayanya, lebih lama dari fase sebelumnya.",
        "phase_added": "Tambahan bersih fase ini", "phase_own": "Balik modal fase ini",
        "phase_best": "Balik modal paling cepat dicapai dengan berhenti di fase {k} ({m} bulan).",
        "per_month": "/bulan",
    },
    "en": {
        "per_problem": "Summary per problem",
        "problem": "Problem", "feature": "Solution", "effect": "Effect",
        "before": "Loss before", "after": "Loss after", "gain": "Gain",
        "revenue": "Higher revenue", "cost": "Lower cost", "capacity": "Staff time",
        "opex_title": "Operating cost per month",
        "item": "Item", "calc": "Calculation", "total": "Total",
        "totals": "Monthly totals",
        "loss_before": "Loss before", "loss_after": "Loss after",
        "difference": "Difference",
        "capacity_out": "Minus freed staff time (not cash)",
        "cash": "Cash actually gained",
        "opex": "Operating cost",
        "net": "Net gain",
        "scenarios": "Scenarios",
        "scenario": "Scenario", "counts": "Counts",
        "gain_month": "Gain/month", "net_month": "Net/month",
        "payback": "Payback (months)", "net_year": "Net/year",
        "conservative": "Conservative", "realistic": "Realistic", "full": "Full",
        "c_conservative": "Lower cost only",
        "c_realistic": "Lower cost + higher revenue",
        "c_full": "Everything, including staff time",
        "never": "never", "immediate": "immediate", "under_one": "under 1",
        "summary": "The upfront cost of {build} is paid back in about {months} months (realistic scenario). After that the net gain is about {year} a year.",
        "summary_free": "There is no upfront cost, so the net gain of {month} a month (about {year} a year) starts in the first month (realistic scenario).",
        "no_payback": "In the realistic scenario the net gain is not positive, so the upfront cost of {build} is never paid back.",
        "conservative_note": "The conservative scenario counts lower costs only, not higher revenue, so it can show no payback even when the realistic scenario is profitable.",
        "capacity_note": "Figures in brackets are freed staff time, not cash.",
        "phases_title": "Result per phase (cumulative, realistic scenario)",
        "until_phase": "Up to phase", "upfront": "Upfront cost", "phase": "Phase",
        "phase_drops": "Phase {k} lowers the net gain from {a} to {b} a month, so it does not pay for itself.",
        "phase_slower": "Phase {k} on its own needs {m} months to cover its cost, longer than the phase before.",
        "phase_added": "Net added by this phase", "phase_own": "Payback of this phase",
        "phase_best": "The fastest payback comes from stopping after phase {k} ({m} months).",
        "per_month": "/month",
    },
}

TYPES = ("revenue", "cost", "capacity")


def months(value, cfg, L):
    if value is None:
        return L["never"]
    if value < 1:
        return L["under_one"]
    return fmt(value, cfg, money=False, digits=1)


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
    if phases:
        build = sum(float(p.get("build_cost", 0)) for p in phases)
        if "build_cost" in data and abs(float(data["build_cost"]) - build) > 0.005:
            warnings_pre = [f"build_cost {data['build_cost']} differs from the sum of phase costs {build}"]
        else:
            warnings_pre = []
    else:
        build = float(data.get("build_cost", 0))
        warnings_pre = []
    opex = float(data.get("opex_monthly", 0))
    warnings = list(warnings_pre)

    gains = {t: 0.0 for t in TYPES}
    rows = []
    for item in data["items"]:
        name = item.get("problem", "?")
        kind = item.get("type")
        if kind not in TYPES:
            warnings.append(f"'{name}': type must be one of {', '.join(TYPES)}")
            continue
        before = float(item["before"])
        if "rate" in item:
            rate = float(item["rate"])
            if not 0 <= rate <= 1:
                warnings.append(f"'{name}': rate must be between 0 and 1")
            after = round(before * (1 - rate), 2)
        elif "after" in item:
            after = float(item["after"])
        else:
            warnings.append(f"'{name}': give either 'after' or 'rate'")
            continue
        if after > before:
            warnings.append(f"'{name}': loss after is larger than loss before")
        gain = round(before - after, 2)
        gains[kind] += gain
        rows.append((item, before, after, gain))

    out = []
    out.append(f"{h} {L['per_problem']}\n")
    has_phase = bool(phases)
    pcol = f" {L['phase']} |" if has_phase else ""
    out.append(f"| {L['problem']} | {L['feature']} |{pcol} {L['effect']} | {L['before']} | {L['after']} | {L['gain']} |")
    out.append("|---|---|" + ("---:|" if has_phase else "") + "---|---:|---:|---:|")
    for item, before, after, gain in rows:
        pval = f" {item.get('phase', 1)} |" if has_phase else ""
        out.append(
            f"| {item['problem']} | {item.get('feature', '')} |{pval} {L[item['type']]} | "
            f"{fmt(-before, cfg)} | {fmt(-after, cfg)} | "
            + (f"({fmt(gain, cfg, sign=True)})" if item["type"] == "capacity" else fmt(gain, cfg, sign=True))
            + " |"
        )
    if any(item["type"] == "capacity" for item, *_ in rows):
        out.append("\n" + L["capacity_note"])

    breakdown = data.get("opex_breakdown") or []
    if breakdown:
        total = round(sum(float(b["value"]) for b in breakdown), 4)
        if abs(total - opex) > 0.005:
            warnings.append(f"operating cost breakdown adds up to {total}, not {opex}")
        out.append(f"\n{h} {L['opex_title']}\n")
        out.append(f"| {L['item']} | {L['calc']} | {cfg['currency']}{L['per_month']} |")
        out.append("|---|---|---:|")
        for b in breakdown:
            out.append(f"| {b['item']} | {b.get('calc', '')} | {fmt(b['value'], cfg)} |")
        out.append(f"| {L['total']} | | {fmt(total, cfg)} |")

    loss_before = sum(r[1] for r in rows)
    loss_after = sum(r[2] for r in rows)
    difference = loss_before - loss_after
    cash = gains["revenue"] + gains["cost"]
    net = cash - opex

    out.append(f"\n{h} {L['totals']}\n")
    out.append(f"| | {cfg['currency']}{L['per_month']} |")
    out.append("|---|---:|")
    out.append(f"| {L['loss_before']} | {fmt(-loss_before, cfg)} |")
    out.append(f"| {L['loss_after']} | {fmt(-loss_after, cfg)} |")
    out.append(f"| {L['difference']} | {fmt(difference, cfg, sign=True)} |")
    if gains["capacity"]:
        out.append(f"| {L['capacity_out']} | {fmt(-gains['capacity'], cfg)} |")
    out.append(f"| {L['cash']} | {fmt(cash, cfg, sign=True)} |")
    out.append(f"| {L['opex']} | {fmt(-opex, cfg)} |")
    out.append(f"| **{L['net']}** | **{fmt(net, cfg, sign=True)}** |")

    scenarios = [
        ("conservative", gains["cost"]),
        ("realistic", gains["cost"] + gains["revenue"]),
        ("full", gains["cost"] + gains["revenue"] + gains["capacity"]),
    ]
    out.append(f"\n{h} {L['scenarios']}\n")
    out.append(f"| {L['scenario']} | {L['counts']} | {L['gain_month']} | {L['net_month']} | {L['payback']} | {L['net_year']} |")
    out.append("|---|---|---:|---:|---:|---:|")
    conservative_fails = False
    for key, gain in scenarios:
        s_net = gain - opex
        if s_net > 0 and build == 0:
            payback = L["immediate"]
        elif s_net > 0:
            payback = months(build / s_net, cfg, L)
        else:
            payback = L["never"]
            conservative_fails = conservative_fails or key == "conservative"
        out.append(
            f"| {L[key]} | {L['c_' + key]} | {fmt(gain, cfg, sign=True)} | {fmt(s_net, cfg, sign=True)} | "
            f"{payback} | {fmt(s_net * 12, cfg, sign=True)} |"
        )

    if phases:
        out.append(f"\n{h} {L['phases_title']}\n")
        out.append(f"| {L['until_phase']} | {L['upfront']} | {L['gain_month']} | {L['opex']} | {L['net_month']} | {L['payback']} | {L['phase_added']} | {L['phase_own']} |")
        out.append("|---|---:|---:|---:|---:|---:|---:|---:|")
        results = []
        prev_net = 0.0
        for p in phases:
            k = p["phase"]
            own_build = float(p.get("build_cost", 0))
            p_build = sum(float(q.get("build_cost", 0)) for q in phases if q["phase"] <= k)
            p_gain = sum(g for it, b_, a_, g in rows if it["type"] != "capacity" and it.get("phase", 1) <= k)
            p_opex = sum(float(x["value"]) for x in breakdown if x.get("phase", 1) <= k) if breakdown else opex
            p_net = p_gain - p_opex
            added = p_net - prev_net
            own_pay = own_build / added if added > 0 else None
            cum_pay = p_build / p_net if p_net > 0 else None
            label = f"{k}. {p['name']}" if p.get("name") else str(k)
            out.append(
                f"| {label} | {fmt(p_build, cfg)} | {fmt(p_gain, cfg, sign=True)} | {fmt(-p_opex, cfg)} | "
                f"{fmt(p_net, cfg, sign=True)} | {months(cum_pay, cfg, L)} | {fmt(added, cfg, sign=True)} | "
                f"{months(own_pay, cfg, L) if own_build > 0 or added <= 0 else L['immediate']} |"
            )
            results.append((k, p_net, cum_pay, added, own_pay))
            prev_net = p_net
        notes = []
        for i, (k, n, cum, added, own) in enumerate(results[1:], start=1):
            prev_own = results[i - 1][4]
            if added <= 0:
                notes.append(L["phase_drops"].format(k=k, a=fmt(results[i - 1][1], cfg), b=fmt(n, cfg)))
            elif own is not None and prev_own is not None and own > prev_own:
                notes.append(L["phase_slower"].format(k=k, m=months(own, cfg, L)))
        paying = [(c, k) for k, n, c, a_, o in results if c is not None]
        if paying and len(results) > 1:
            c, k = min(paying)
            if k != results[-1][0]:
                notes.append(L["phase_best"].format(k=k, m=months(c, cfg, L)))
        if notes:
            out.append("\n" + " ".join(notes))

    if net > 0 and build > 0:
        out.append("\n" + L["summary"].format(
            build=fmt(build, cfg),
            months=months(build / net, cfg, L),
            year=fmt(net * 12, cfg),
        ))
    elif net > 0:
        out.append("\n" + L["summary_free"].format(month=fmt(net, cfg), year=fmt(net * 12, cfg)))
    else:
        out.append("\n" + L["no_payback"].format(build=fmt(build, cfg)))
    if conservative_fails and net > 0:
        out.append("\n" + L["conservative_note"])

    print("\n".join(out))
    for w in warnings:
        print(f"WARNING: {w}", file=sys.stderr)
    return 1 if warnings else 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__, file=sys.stderr)
        sys.exit(2)
    sys.exit(main(sys.argv[1]))
