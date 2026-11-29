"""Stamp shared asset links with a content hash so browsers never mix new pages with stale CSS/JS.

Run after editing shared.css, ui.js or dsm-engine.js:  python tools/bump_assets.py
"""
import hashlib, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
ASSETS = ["shared.css", "ui.js", "dsm-engine.js"]

def main():
    ver = {a: hashlib.sha1((ROOT / a).read_bytes()).hexdigest()[:8] for a in ASSETS}
    for page in sorted(ROOT.glob("*.html")):
        s = page.read_text(encoding="utf-8")
        new = s
        for a, v in ver.items():
            new = re.sub(r'((?:href|src)="/?' + re.escape(a) + r')(\?v=[0-9a-f]+)?"', rf'\1?v={v}"', new)
        if new != s:
            page.write_text(new, encoding="utf-8")
            print(f"updated {page.name}")
    print("versions:", ver)

if __name__ == "__main__":
    main()
