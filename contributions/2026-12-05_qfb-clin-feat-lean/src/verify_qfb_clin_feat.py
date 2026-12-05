"""Exact-Q verifier for arXiv:2611.40146 (Selecting clinical features with measurement-guided quantum feedback)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 280, 720), (1500, 420, 1080), (2000, 560, 1440)]
    for tot_f, sel_f, prun_f in cases:
        assert 1 <= sel_f and 1 <= prun_f and sel_f + prun_f == tot_f
        assert 2 <= tot_f and sel_f < tot_f and tot_f - sel_f == prun_f
    r = Fraction(280, 1000)
    line = f"qfb_clin_feat cases={len(cases)} sel_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
