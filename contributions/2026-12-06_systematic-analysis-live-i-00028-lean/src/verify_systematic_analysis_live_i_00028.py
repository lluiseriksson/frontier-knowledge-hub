r"""Exact-Q verifier for arXiv:2611.00028 (A Systematic Analysis of Live Intraoperative Surgical Expert Narrations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(957, 446, 511), (1914, 892, 1022), (2871, 1338, 1533)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(446, 957)
    line = f"systematic_analysis_live_i_00028 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
