"""Font check: which face really renders for each font role of each pack.

Usage (from templates/):  python fontcheck.py [pack-id ...]
Prints pack | role | family used | licensed / fallback / SYSTEM. SYSTEM means the stack fell through to
Arial, Georgia, Impact or a generic family: the pack's look is then not what its file describes. Fix the
stack in css/packs.css or add the free face to fonts/ + css/fonts.css. Exit code 1 if any role is SYSTEM.
Run alone (no other headless check in parallel).
"""
import re
import subprocess
import sys
import tempfile
from pathlib import Path

from export import available_browsers

HERE = Path(__file__).resolve().parent


def packs() -> list[str]:
    css = (HERE / "css" / "packs.css").read_text(encoding="utf-8")
    return list(dict.fromkeys(re.findall(r'\[data-pack="([\w-]+)"\]\s*\{', css)))


def check(pack: str) -> list[tuple[str, str, str]]:
    url = (HERE / "fontcheck.html").as_uri() + f"?pack={pack}"
    for b in available_browsers():
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as prof:
            try:
                r = subprocess.run([b, "--headless=new", "--disable-gpu", "--no-first-run", "--allow-file-access-from-files",
                                    "--virtual-time-budget=8000", f"--user-data-dir={prof}", "--dump-dom", url],
                                   capture_output=True, text=True, encoding="utf-8", timeout=90)
            except subprocess.TimeoutExpired:
                continue
        m = re.search(r"FONTCHECK\n(.*?)</pre>", r.stdout, re.S)
        if m:
            return [tuple(l.split("\t")) for l in m.group(1).strip().splitlines()]
    return [("?", "no output", "ERROR")]


def main() -> int:
    bad = 0
    for p in sys.argv[1:] or packs():
        for role, fam, kind in check(p):
            if kind in ("SYSTEM", "ERROR"):
                bad += 1
            print(f"{p:24s} {role:16s} {fam:30s} {kind}")
    print("RESULT:", "FAIL" if bad else "OK", f"({bad} roles on system fonts)" if bad else "")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
