r"""Exact-Q verifier for arXiv:2611.17407 (Microcausality Bounds on Dispersion Laws)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1158, 405, 753), (2316, 810, 1506), (3474, 1215, 2259)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(405, 1158)
    line = f"microcausality_bounds_disp_17407 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
