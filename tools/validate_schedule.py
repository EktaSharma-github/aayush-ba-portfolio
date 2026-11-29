"""Net schedule validator: EPM vs RLDC FTP source.

Compares the 96 fifteen-minute time blocks for every entity in two net-schedule files and writes an
HTML report listing mismatches beyond a tolerance, blocks missing from either side, and a summary.

Portfolio re-creation of an internal tool. The original pulled the FTP file automatically; use
--ftp-host/--ftp-path to do the same, or pass a local file with --ftp-file.

Usage:
    python validate_schedule.py --epm sample_data/epm_net_schedule_2026-11-28.csv \
        --ftp-file sample_data/ftp_net_schedule_2026-11-28.csv --tolerance 1.0 --out report.html
"""
import argparse, csv, ftplib, html, io, sys
from datetime import datetime
from pathlib import Path

def read_schedule(fh):
    data = {}
    for row in csv.DictReader(fh):
        data[(row["entity"].strip(), int(row["block"]))] = float(row["mw"])
    return data

def fetch_ftp(host, path, user, password):
    buf = io.BytesIO()
    with ftplib.FTP(host) as ftp:
        ftp.login(user or "anonymous", password or "")
        ftp.retrbinary(f"RETR {path}", buf.write)
    return io.StringIO(buf.getvalue().decode("utf-8"))

def compare(epm, ftp, tolerance):
    issues = []
    for key in sorted(set(epm) | set(ftp)):
        e, f = epm.get(key), ftp.get(key)
        if e is None or f is None:
            issues.append({"entity": key[0], "block": key[1], "epm": e, "ftp": f, "diff": None,
                           "type": "Missing in EPM" if e is None else "Missing in FTP"})
        elif abs(e - f) > tolerance:
            issues.append({"entity": key[0], "block": key[1], "epm": e, "ftp": f, "diff": round(f - e, 2),
                           "type": "Value mismatch"})
    return issues

def block_time(b):
    m = (b - 1) * 15
    return f"{m // 60:02d}:{m % 60:02d}"

def report(issues, epm, ftp, tolerance, out):
    esc = html.escape
    fmt = lambda v: "—" if v is None else f"{v:,.2f}"
    entities = sorted({k[0] for k in epm} | {k[0] for k in ftp})
    by_entity = {e: sum(1 for i in issues if i["entity"] == e) for e in entities}
    rows = "".join(
        f"<tr><td>{esc(i['entity'])}</td><td>{i['block']}</td><td>{block_time(i['block'])}</td>"
        f"<td class=n>{fmt(i['epm'])}</td><td class=n>{fmt(i['ftp'])}</td><td class=n>{fmt(i['diff'])}</td>"
        f"<td>{esc(i['type'])}</td></tr>" for i in issues)
    summary = "".join(f"<tr><td>{esc(e)}</td><td class=n>{n}</td><td>{'OK' if n == 0 else 'Check'}</td></tr>"
                      for e, n in by_entity.items())
    status = "PASS: schedules match" if not issues else f"{len(issues)} issue(s) found"
    Path(out).write_text(f"""<!doctype html><meta charset=utf-8><title>Net schedule validation</title>
<style>body{{font:15px system-ui;margin:24px;max-width:1000px}}table{{border-collapse:collapse;margin:12px 0 24px}}
td,th{{border-bottom:1px solid #ddd;padding:6px 10px;text-align:left}}.n{{text-align:right}}h1{{margin-bottom:4px}}</style>
<h1>Net schedule validation: EPM vs RLDC FTP</h1>
<p>Generated {datetime.now():%Y-%m-%d %H:%M} · tolerance ±{tolerance} MW · {len(entities)} entities × 96 blocks</p>
<h2>{status}</h2><h3>By entity</h3><table><tr><th>Entity</th><th>Issues</th><th>Status</th></tr>{summary}</table>
<h3>Details</h3><table><tr><th>Entity</th><th>Block</th><th>Start</th><th>EPM MW</th><th>FTP MW</th><th>FTP − EPM</th><th>Type</th></tr>{rows}</table>
""", encoding="utf-8")

def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--epm", required=True, help="CSV exported from EPM (block,time,entity,mw)")
    src = p.add_mutually_exclusive_group(required=True)
    src.add_argument("--ftp-file", help="local copy of the FTP schedule CSV")
    src.add_argument("--ftp-host", help="FTP host to download the schedule from")
    p.add_argument("--ftp-path"); p.add_argument("--ftp-user"); p.add_argument("--ftp-pass")
    p.add_argument("--tolerance", type=float, default=1.0, help="allowed difference in MW (default 1.0)")
    p.add_argument("--out", default="validation_report.html")
    a = p.parse_args(argv)
    with open(a.epm, newline="") as fh:
        epm = read_schedule(fh)
    if a.ftp_file:
        with open(a.ftp_file, newline="") as fh:
            ftp = read_schedule(fh)
    else:
        ftp = read_schedule(fetch_ftp(a.ftp_host, a.ftp_path, a.ftp_user, a.ftp_pass))
    issues = compare(epm, ftp, a.tolerance)
    report(issues, epm, ftp, a.tolerance, a.out)
    print(f"{len(issues)} issue(s); report written to {a.out}")
    return 1 if issues else 0

if __name__ == "__main__":
    sys.exit(main())
