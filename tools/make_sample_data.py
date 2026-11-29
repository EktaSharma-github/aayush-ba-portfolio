"""Generate sample 96-block net-schedule files: one as exported from EPM, one as published on the RLDC FTP.

Values are synthetic. A handful of mismatches are injected so the validator has something to find.
"""
import csv, math, random
from pathlib import Path

ENTITIES = ["DISCOM_NET", "CENTRAL_SECTOR", "STATE_THERMAL", "SOLAR_RE", "WIND_RE", "IEX_DAM", "BILATERAL"]
BASE = {"DISCOM_NET": 3900, "CENTRAL_SECTOR": 1750, "STATE_THERMAL": 1400, "SOLAR_RE": 0,
        "WIND_RE": 180, "IEX_DAM": 300, "BILATERAL": 250}

def block_time(b):
    m = (b - 1) * 15
    return f"{m // 60:02d}:{m % 60:02d}-{(m + 15) // 60 % 24:02d}:{(m + 15) % 60:02d}"

def value(entity, b, rng):
    h = (b - 1) / 4
    if entity == "SOLAR_RE":
        return round(max(0.0, 650 * math.sin(math.pi * (h - 6) / 12)) if 6 <= h <= 18 else 0.0, 2)
    peak = 1 + 0.18 * math.exp(-((h - 19.5) ** 2) / 4) + 0.08 * math.exp(-((h - 10) ** 2) / 6)
    return round(BASE[entity] * peak + rng.uniform(-15, 15), 2)

def main(out=Path(__file__).parent / "sample_data", date="2026-11-28", seed=7):
    rng = random.Random(seed)
    out.mkdir(exist_ok=True)
    rows = [(b, block_time(b), e, value(e, b, rng)) for b in range(1, 97) for e in ENTITIES]
    ftp = [list(r) for r in rows]
    for idx in rng.sample(range(len(ftp)), 9):          # inject mismatches
        ftp[idx][3] = round(ftp[idx][3] + rng.choice([-1, 1]) * rng.uniform(5, 60), 2)
    ftp = [r for r in ftp if not (r[2] == "BILATERAL" and r[0] in (73, 74))]   # two missing blocks
    for name, data in (("epm", rows), ("ftp", ftp)):
        with open(out / f"{name}_net_schedule_{date}.csv", "w", newline="") as f:
            w = csv.writer(f); w.writerow(["block", "time", "entity", "mw"]); w.writerows(data)
    print(f"Wrote sample files to {out}")

if __name__ == "__main__":
    main()
