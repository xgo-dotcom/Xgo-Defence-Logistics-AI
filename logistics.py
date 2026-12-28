#!/usr/bin/env python3
"""
Xgo Defence Logistics AI Starter — US$99
NON-WEAPON, NON-COMBAT administrative support only.

Helps with training scheduling, equipment maintenance tracking and
supply delivery planning, using sample data only.

What it does NOT do:
- No weapons, no targeting, no surveillance, no intelligence, no combat.
- No autonomous decisions — human-in-the-loop only.
- No network access, no classified data, no real defence systems.
- Educational only. Not for operational military use.
"""
import json
import sys
from datetime import date
from pathlib import Path

VERSION = "1.3.2"

HERE = Path(__file__).resolve().parent
DATA_FILE = HERE / "sample_data.json"
TODAY = date(2026, 12, 10)  # sample-data "today"; change in config (demo_date)


def load_config():
    """Load settings from config.json / config.example.json.
    Bad or missing config falls back to 14 days with a warning, never a crash.
    Returns (warning_days, plan_date). plan_date defaults to the sample-data
    date so the sample plan is reproducible; set "demo_date" in config to change it."""
    days = 14
    plan_date = TODAY
    for name in ("config.json", "config.example.json"):
        path = HERE / name
        if path.exists():
            try:
                data = json.loads(path.read_text(encoding="utf-8"))
                if isinstance(data, dict):
                    if "maintenance_warning_days" in data:
                        days = int(data["maintenance_warning_days"])
                        if days < 0:
                            raise ValueError("maintenance_warning_days must be 0 or more")
                    if "demo_date" in data:
                        plan_date = parse(str(data["demo_date"]))
                break
            except (OSError, ValueError, TypeError) as exc:
                print(f"Warning: could not read config {name} ({exc}); using 14 days.",
                      file=sys.stderr)
                break
    return days, plan_date


def load_data(path=DATA_FILE):
    """Load and validate a data file. Raises ValueError with a clear
    message instead of crashing on a missing key or bad date."""
    try:
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
    except FileNotFoundError:
        raise ValueError(f"data file not found: {path}")
    except json.JSONDecodeError as exc:
        raise ValueError(f"data file is not valid JSON: {exc}")
    except OSError as exc:
        raise ValueError(f"could not read data file {path}: {exc}")
    if not isinstance(data, dict):
        raise ValueError("data file must be a JSON object with training_sessions, equipment and supply_deliveries")
    for key in ("training_sessions", "equipment", "supply_deliveries"):
        if key not in data or not isinstance(data[key], list):
            raise ValueError(f"data file is missing a list called '{key}'")
    for s in data["training_sessions"]:
        for field in ("id", "title", "date", "time", "location"):
            if field not in s:
                raise ValueError(f"a training session is missing '{field}': {s}")
        if "attendees" in s and not isinstance(s["attendees"], int):
            raise ValueError(f"a training session has a bad 'attendees' (must be a whole number): {s}")
        parse(s["date"])  # raises a clear error if the date is bad
    for e in data["equipment"]:
        for field in ("id", "name", "type", "next_maintenance_due", "status"):
            if field not in e:
                raise ValueError(f"an equipment item is missing '{field}': {e}")
        parse(e["next_maintenance_due"])
    for d in data["supply_deliveries"]:
        for field in ("id", "item", "quantity", "delivery_date", "destination", "status"):
            if field not in d:
                raise ValueError(f"a supply delivery is missing '{field}': {d}")
        parse(d["delivery_date"])
    return data


def parse(d):
    try:
        y, m, dd = (int(x) for x in str(d).split("-"))
        return date(y, m, dd)
    except (ValueError, TypeError):
        raise ValueError(f"bad date '{d}' — use YYYY-MM-DD, e.g. 2026-12-14")


def check_conflicts(sessions):
    seen = {}
    conflicts = []
    for s in sessions:
        key = (s["date"], s["time"], s["location"])
        if key in seen:
            conflicts.append(
                f"CONFLICT: {s['id']} '{s['title']}' clashes with "
                f"{seen[key]} at {s['location']} on {s['date']} at {s['time']}"
            )
        else:
            seen[key] = f"{s['id']} '{s['title']}'"
    return conflicts


def check_maintenance(equipment, warning_days=14, today=TODAY):
    alerts = []
    for e in equipment:
        due = parse(e["next_maintenance_due"])
        if due < today:
            alerts.append(
                f"OVERDUE: {e['id']} {e['name']} — maintenance was due {e['next_maintenance_due']}"
            )
        elif (due - today).days <= warning_days:
            alerts.append(
                f"DUE SOON: {e['id']} {e['name']} — maintenance due {e['next_maintenance_due']} "
                f"({(due - today).days} days)"
            )
    return alerts


def show_plan(data, warning_days=14, plan_date=TODAY):
    print("=== Xgo Defence Logistics — Training & Supply Planner ===")
    print(f"Plan date: {plan_date}\n")

    print(f"-- Training sessions ({len(data['training_sessions'])}) --")
    for s in sorted(data["training_sessions"], key=lambda x: (x["date"], x["time"])):
        print(f"  {s['date']} {s['time']}  {s['id']}  {s['title']} — {s['location']} ({s.get('attendees', 0)} attendees)")
    print()

    conflicts = check_conflicts(data["training_sessions"])
    if conflicts:
        print("-- Scheduling conflicts --")
        for c in conflicts:
            print(f"  ! {c}")
    else:
        print("-- Scheduling conflicts: none found --")
    print()

    print(f"-- Equipment ({len(data['equipment'])}) --")
    for e in data["equipment"]:
        print(f"  {e['id']}  {e['name']} ({e['type']}) — next maintenance {e['next_maintenance_due']}, {e['status']}")
    print()
    for a in check_maintenance(data["equipment"], warning_days, plan_date):
        print(f"  ! {a}")
    print()

    print(f"-- Supply deliveries ({len(data['supply_deliveries'])}) --")
    for d in sorted(data["supply_deliveries"], key=lambda x: x["delivery_date"]):
        print(f"  {d['delivery_date']}  {d['id']}  {d['item']} x{d['quantity']} -> {d['destination']} ({d['status']})")
    print()
    print("A human must review every plan before acting. See SAFETY.md.")


def write_html_report(report_path=None):
    if report_path is None:
        report_path = HERE / "logistics-report.html"
    """Write a realistic tabbed HTML report from the sample data."""
    try:
        data = load_data(DATA_FILE)
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1
    days, plan_date = load_config()
    conflicts = check_conflicts(data["training_sessions"])
    maint = check_maintenance(data["equipment"], days, plan_date)
    sess_rows = "".join(f"<tr><td>{s['date']}</td><td>{s['time']}</td><td>{s['id']}</td><td>{s['title']}</td><td>{s['location']}</td><td>{s.get('attendees', 0)}</td></tr>" for s in sorted(data["training_sessions"], key=lambda x: (x["date"], x["time"])))
    eq_rows = "".join(f"<tr><td>{e['id']}</td><td>{e['name']}</td><td>{e['type']}</td><td>{e['next_maintenance_due']}</td><td>{e['status']}</td></tr>" for e in data["equipment"])
    sup_rows = "".join(f"<tr><td>{x['delivery_date']}</td><td>{x['id']}</td><td>{x['item']}</td><td>{x['quantity']}</td><td>{x['destination']}</td><td>{x['status']}</td></tr>" for x in sorted(data["supply_deliveries"], key=lambda x: x["delivery_date"]))
    alerts = "".join(f"<li>{c}</li>" for c in conflicts + maint) or "<li>No conflicts or maintenance alerts.</li>"
    html = f"""<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>Defence Logistics — Plan</title>
<style>body{{font-family:Arial,sans-serif;background:#F4F6F8;color:#1B2A3A;font-size:18px;margin:0}}header{{background:#0F2A44;color:#fff;padding:20px 24px}}h1{{margin:0;font-size:26px}}h1 span{{background:#C9A227;color:#1B2A3A;font-size:14px;padding:3px 10px;border-radius:20px}}nav{{display:flex;gap:8px;background:#fff;border-bottom:2px solid #0E7C7B;padding:10px 24px;flex-wrap:wrap}}nav button{{font-size:17px;padding:10px 16px;border:1px solid #D8E0E8;background:#fff;border-radius:8px;cursor:pointer}}nav button.active{{background:#0E7C7B;color:#fff}}main{{max-width:960px;margin:0 auto;padding:24px}}.card{{background:#fff;border:1px solid #D8E0E8;border-radius:12px;padding:20px;margin-bottom:16px}}.screen{{display:none}}.screen.active{{display:block}}table{{width:100%;border-collapse:collapse;font-size:17px}}th,td{{text-align:left;padding:10px;border-bottom:1px solid #D8E0E8}}th{{background:#0F2A44;color:#fff}}</style></head><body>
<header><h1>Defence Logistics — Training &amp; Supply Plan <span>v1.3.2</span></h1><p>Plan date: {plan_date} · {len(data['training_sessions'])} sessions · {len(data['equipment'])} equipment items · {len(data['supply_deliveries'])} deliveries</p></header>
<nav><button data-s="plan" class="active">Plan</button><button data-s="equip">Equipment</button><button data-s="supply">Deliveries</button><button data-s="help">Help &amp; Privacy</button></nav><main>
<section class="screen active" id="plan"><div class="card"><h2>Training sessions</h2><table><tr><th>Date</th><th>Time</th><th>ID</th><th>Title</th><th>Location</th><th>Attendees</th></tr>{sess_rows}</table><h3>Alerts</h3><ul>{alerts}</ul></div></section>
<section class="screen" id="equip"><div class="card"><h2>Equipment</h2><table><tr><th>ID</th><th>Name</th><th>Type</th><th>Next maintenance</th><th>Status</th></tr>{eq_rows}</table></div></section>
<section class="screen" id="supply"><div class="card"><h2>Supply deliveries</h2><table><tr><th>Date</th><th>ID</th><th>Item</th><th>Qty</th><th>Destination</th><th>Status</th></tr>{sup_rows}</table></div></section>
<section class="screen" id="help"><div class="card"><h2>Help &amp; Privacy</h2><p>Run <code>python3 logistics.py</code> for the text plan, or <code>--report</code> for this report. Settings live in <code>config.example.json</code> (maintenance warning days, plan date). See SAFETY.md and PRIVACY.md — this tool works offline, sends nothing anywhere, and has no account or tracking.</p></div></section></main>
<script>document.querySelectorAll('nav button').forEach(b=>b.addEventListener('click',()=>{{document.querySelectorAll('.screen').forEach(s=>s.classList.remove('active'));document.getElementById(b.dataset.s).classList.add('active');document.querySelectorAll('nav button').forEach(x=>x.classList.toggle('active',x===b));}}));</script></body></html>"""
    Path(report_path).write_text(html, encoding="utf-8")
    print(f"HTML report written to: {report_path}")
    return 0


def main(argv):
    if len(argv) > 1 and argv[1] in ("--version", "-V"):
        print(f"logistics.py {VERSION}")
        return 0
    if "--report" in argv:
        idx = argv.index("--report")
        report_path = argv[idx + 1] if idx + 1 < len(argv) else None
        argv = [a for a in argv if a not in ("--report", report_path)] if idx + 1 < len(argv) else [a for a in argv if a != "--report"]
        return write_html_report(report_path)
    if len(argv) > 1 and argv[1] in ("-h", "--help", "help"):
        print("Usage: python3 logistics.py [--demo] [path/to/data.json]")
        print("  --demo     run on the included sample_data.json (default)")
        print("  --version  print the version and exit")
        print("  --report [file]  write a tabbed HTML report (default: logistics-report.html)")
        print("  --help     show this help")
        print("  <file>   run on your own JSON file in the same format")
        print("Example: python3 logistics.py --demo")
        return 0
    path = DATA_FILE
    args = [a for a in argv[1:] if a != "--demo"]
    if len(args) > 1:
        print(f"Error: too many arguments — give one data file, e.g. python3 logistics.py your-data.json",
              file=sys.stderr)
        return 1
    if args:
        if args[0].startswith("-"):
            print(f"Error: unknown option '{args[0]}'. Try: python3 logistics.py --help",
                  file=sys.stderr)
            return 1
        path = Path(args[0])
    if not path.exists():
        print(f"Data file not found: {path}", file=sys.stderr)
        return 1
    try:
        data = load_data(path)
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1
    days, plan_date = load_config()
    show_plan(data, days, plan_date)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
