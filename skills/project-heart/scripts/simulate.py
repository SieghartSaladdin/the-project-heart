#!/usr/bin/env python3
"""Totals, scenarios, and payback for a project-heart simulation.

Usage:
    python3 simulate.py inputs.json

Input JSON (amounts in one unit, for example millions of rupiah):
{
  "lang": "id",              # "id" or "en": language of the printed labels
  "currency": "Rp",
  "unit": "jt",              # printed after amounts
  "decimal": ",",            # decimal separator in the output
  "build_cost": 85,
  "opex_monthly": 3,
  "opex_breakdown": [        # optional; a warning is printed if it does not add up
    {"item": "Server", "calc": "VPS + backup", "value": 0.5}
  ],
  "items": [
    {"problem": "Units stuck in repair", "feature": "Repair ticket with alert",
     "type": "revenue", "before": 5.4, "after": 0}
  ]
}

"type" is "revenue" (money not earned or not collected), "cost" (money spent or
lost), or "capacity" (staff time freed; shown but kept out of the cash total).
"before" and "after" are monthly losses, both positive numbers.
"""

import json
import sys

LABELS = {
    "id": {
        "per_problem": "Per masalah",
        "problem": "Masalah", "feature": "Fitur", "effect": "Dampak",
        "before": "Rugi sebelum", "after": "Rugi sesudah", "gain": "Untung",
        "revenue": "Pendapatan naik", "cost": "Biaya turun", "capacity": "Waktu staf",
        "totals": "Total per bulan",
        "loss_before": "Kerugian sebelum", "loss_after": "Kerugian sesudah",
        "difference": "Selisih",
        "capacity_out": "Waktu staf yang terbebas, tidak dihitung sebagai uang",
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
        "never": "tidak balik modal",
        "summary": "Biaya pembuatan {build} kembali dalam sekitar {months} bulan (skenario realistis). Setelah itu untung bersih sekitar {year} per tahun.",
        "no_payback": "Pada skenario realistis, untung bersih tidak positif, jadi biaya pembuatan {build} tidak kembali.",
        "per_month": "/bulan",
    },
    "en": {
        "per_problem": "Per problem",
        "problem": "Problem", "feature": "Feature", "effect": "Effect",
        "before": "Loss before", "after": "Loss after", "gain": "Gain",
        "revenue": "Higher revenue", "cost": "Lower cost", "capacity": "Staff time",
        "totals": "Monthly totals",
        "loss_before": "Loss before", "loss_after": "Loss after",
        "difference": "Difference",
        "capacity_out": "Freed staff time, not counted as cash",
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
        "never": "never",
        "summary": "The build cost of {build} is paid back in about {months} months (realistic scenario). After that the net gain is about {year} a year.",
        "no_payback": "In the realistic scenario the net gain is not positive, so the build cost of {build} is never paid back.",
        "per_month": "/month",
    },
}

TYPES = ("revenue", "cost", "capacity")


def fmt(value, cfg, sign=False, money=True, digits=2):
    value = round(float(value), digits)
    text = f"{abs(value):,.{digits}f}".rstrip("0").rstrip(".")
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
    items = data["items"]
    build = float(data["build_cost"])
    opex = float(data["opex_monthly"])
    warnings = []

    gains = {t: 0.0 for t in TYPES}
    rows = []
    for item in items:
        kind = item.get("type")
        if kind not in TYPES:
            warnings.append(f"'{item.get('problem')}': type must be one of {', '.join(TYPES)}")
            continue
        before, after = float(item["before"]), float(item["after"])
        if after > before:
            warnings.append(f"'{item['problem']}': loss after is larger than loss before")
        gain = before - after
        gains[kind] += gain
        rows.append((item, before, after, gain))

    breakdown = data.get("opex_breakdown") or []
    if breakdown:
        total = round(sum(float(b["value"]) for b in breakdown), 4)
        if abs(total - opex) > 0.005:
            warnings.append(f"operating cost breakdown adds up to {total}, not {opex}")

    out = []
    out.append(f"## {L['per_problem']}\n")
    out.append(f"| {L['problem']} | {L['feature']} | {L['effect']} | {L['before']} | {L['after']} | {L['gain']} |")
    out.append("|---|---|---|---:|---:|---:|")
    for item, before, after, gain in rows:
        out.append(
            f"| {item['problem']} | {item.get('feature', '')} | {L[item['type']]} | "
            f"{fmt(-before, cfg)} | {fmt(-after, cfg)} | {fmt(gain, cfg, sign=True)} |"
        )

    loss_before = sum(r[1] for r in rows)
    loss_after = sum(r[2] for r in rows)
    difference = loss_before - loss_after
    cash = gains["revenue"] + gains["cost"]
    net = cash - opex

    out.append(f"\n## {L['totals']}\n")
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
    out.append(f"\n## {L['scenarios']}\n")
    out.append(f"| {L['scenario']} | {L['counts']} | {L['gain_month']} | {L['net_month']} | {L['payback']} | {L['net_year']} |")
    out.append("|---|---|---:|---:|---:|---:|")
    for key, gain in scenarios:
        s_net = gain - opex
        payback = fmt(build / s_net, cfg, money=False, digits=1) if s_net > 0 else L["never"]
        out.append(
            f"| {L[key]} | {L['c_' + key]} | {fmt(gain, cfg)} | {fmt(s_net, cfg)} | "
            f"{payback} | {fmt(s_net * 12, cfg, digits=1)} |"
        )

    if net > 0:
        out.append("\n" + L["summary"].format(
            build=fmt(build, cfg),
            months=fmt(build / net, cfg, money=False, digits=1),
            year=fmt(net * 12, cfg, digits=1),
        ))
    else:
        out.append("\n" + L["no_payback"].format(build=fmt(build, cfg)))

    print("\n".join(out))
    for w in warnings:
        print(f"WARNING: {w}", file=sys.stderr)
    return 1 if warnings else 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__, file=sys.stderr)
        sys.exit(2)
    sys.exit(main(sys.argv[1]))
