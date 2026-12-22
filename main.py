"""Funniest One-Line Excuse for Wearing Pajamas All Day.

Brief: one line (<=200 chars), funniest/most human/most original excuse.
PLAYBOOK humor: one punch, <=60% of gate, mundane specific detail,
sting in last clause, avoid generic lazy/comfy lines the field copies.
"""
import os

TITLE = "The pants unionized at 7 a.m."
GATE = 200
CANDIDATES = [
    "My real pants unionized at 7 a.m. and demanded weekends, so the pajamas are management now.",
    "I dressed for the job I want: the pajamas have seniority, a pension, and my full respect.",
    "The laundry ate one sock and promoted the pajamas to full-time employee of the month.",
]
LINE = CANDIDATES[0]

def check(line):
    assert len(set(CANDIDATES)) == 3
    assert all(1 <= len(c) <= GATE for c in CANDIDATES)
    assert "\n" not in line and line.strip() == line and "  " not in line
    assert len(line) <= int(GATE * 0.6)
    assert "pajamas" in line.lower() and "7 a.m." in line
    assert 25 <= len(TITLE) <= 45

def main():
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"{TITLE} | {len(LINE)}/{GATE}: {LINE}")

if __name__ == "__main__":
    main()
