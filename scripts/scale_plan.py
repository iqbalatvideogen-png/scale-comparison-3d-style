#!/usr/bin/env python3
"""Plan a scale-comparison sequence from a CSV of sizes.

CSV columns: id,name,value,unit[,source,convention]
Units: mm, cm, m, km, ft, mi (lengths). Values are converted to metres.

Prints: sorted line-up, neighbour ratios (flags jumps > --max-ratio), x positions on one depth line,
and log-spaced camera keys {t, d, x, y} ready to paste into CAM.keys in templates/scene.html.

Example:
  scale_plan.py table.csv --duration 16 --aspect 16:9 --hold 1.6
"""
import argparse, csv, math, json, sys

UNIT = {"mm": 1e-3, "cm": 1e-2, "m": 1.0, "km": 1e3, "ft": 0.3048, "mi": 1609.344}

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("csv")
    ap.add_argument("--duration", type=float, default=16.0)
    ap.add_argument("--hold", type=float, default=1.6, help="seconds on the anchor before moving")
    ap.add_argument("--end-hold", type=float, default=3.0, help="seconds of final hold")
    ap.add_argument("--aspect", default="16:9", choices=["16:9", "9:16"])
    ap.add_argument("--max-ratio", type=float, default=30.0)
    a = ap.parse_args()

    rows = []
    with open(a.csv, newline="") as f:
        for r in csv.DictReader(f):
            u = r["unit"].strip().lower()
            if u not in UNIT:
                sys.exit(f"unknown unit '{u}' in row {r.get('id')}")
            v = float(r["value"]) * UNIT[u]
            if v <= 0:
                sys.exit(f"non-positive value in row {r.get('id')}")
            rows.append({"id": r["id"], "name": r["name"], "m": v, "source": (r.get("source") or "").strip()})
    if len(rows) < 2:
        sys.exit("need at least two rows")
    rows.sort(key=lambda r: r["m"])

    print("LINE-UP (sorted)")
    warn = 0
    x = 0.0
    prev = None
    for r in rows:
        w = r["m"] * 0.5  # assume footprint ~ half the height; adjust in the scene
        if prev is not None:
            x += prev["w"] / 2 + 0.3 * max(prev["w"], w) + w / 2
            ratio = r["m"] / prev["m"]
            flag = "  <-- add an intermediate object" if ratio > a.max_ratio else ""
            warn |= bool(flag)
            print(f"  {r['name']:<28} {r['m']:>12,.2f} m   x{ratio:,.1f} vs previous{flag}")
        else:
            print(f"  {r['name']:<28} {r['m']:>12,.2f} m   (anchor)")
        if not r["source"]:
            print(f"    ! no source for '{r['id']}'")
            warn = 1
        r["w"], r["x"] = w, x
        prev = r

    fov = 38 if a.aspect == "16:9" else 62
    fill = 0.55  # tallest visible object fills ~55% of frame height
    def dist(h):
        return h / fill / (2 * math.tan(math.radians(fov) / 2))
    move = a.duration - a.hold - a.end_hold
    total_decades = math.log10(rows[-1]["m"] / rows[0]["m"])
    keys = [{"t": 0.0, "d": round(dist(rows[0]["m"]), 2), "x": round(rows[0]["x"], 2), "y": round(rows[0]["m"] * 0.55, 2)},
            {"t": a.hold, "d": round(dist(rows[0]["m"]), 2), "x": round(rows[0]["x"], 2), "y": round(rows[0]["m"] * 0.55, 2)}]
    t = a.hold
    for i in range(1, len(rows)):
        dec = math.log10(rows[i]["m"] / rows[i - 1]["m"])
        t += move * dec / total_decades if total_decades > 0 else move / (len(rows) - 1)
        cx = (rows[0]["x"] + rows[i]["x"]) / 2
        keys.append({"t": round(t, 2), "d": round(dist(rows[i]["m"]) * 1.15, 2), "x": round(cx, 2), "y": round(rows[i]["m"] * 0.45, 2)})
    keys.append({"t": a.duration, **{k: round(v * (1.06 if k == "d" else 1), 2) for k, v in keys[-1].items() if k != "t"}})
    print("\nPOSITIONS (x, metres)")
    for r in rows:
        print(f"  {r['id']}: x={r['x']:.2f}  h={r['m']:.2f}")
    print("\nCAM.keys = [")
    for k in keys:
        print("  " + json.dumps(k) + ",")
    print("]")
    print("\nEqual screen time per x10 of scale: %.2f s/decade" % (move / total_decades if total_decades else 0))
    sys.exit(1 if warn else 0)

if __name__ == "__main__":
    main()
