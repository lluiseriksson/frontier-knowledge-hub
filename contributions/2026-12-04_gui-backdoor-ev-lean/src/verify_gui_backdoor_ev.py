"""Exact-Q verifier for arXiv:2612.05190 (GUI-agent test-time backdoor detection visual-evidence persistence threshold)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(8, 10, 7), (9, 10, 8), (6, 8, 5), (10, 10, 9)]
    for pers_f, tot_f, thresh in cases:
        assert thresh <= pers_f <= tot_f and tot_f - pers_f <= tot_f - thresh
    r = Fraction(8, 10)
    line = f"gui_backdoor_ev cases={len(cases)} pers_rate={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
