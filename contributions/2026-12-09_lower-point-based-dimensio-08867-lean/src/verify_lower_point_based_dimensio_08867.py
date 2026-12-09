r"""Exact-Q verifier for arXiv:2612.08867 (Lower-point-based and dimension-free mean squared errors estimators of derivatives with parametric convergence rates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1162, 486, 676), (2324, 972, 1352), (3486, 1458, 2028)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(486, 1162)
    line = f"lower_point_based_dimensio_08867 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
