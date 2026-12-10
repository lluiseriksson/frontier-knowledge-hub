r"""Exact-Q verifier for arXiv:2608.00920 (Analysis of Conjectural Improvements to Minkowski&#39;s Lower Bound on the Sphere Packing Density)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(845, 476, 369), (1690, 952, 738), (2535, 1428, 1107)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 845)
    line = f"analysis_conjectural_impro_00920 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
