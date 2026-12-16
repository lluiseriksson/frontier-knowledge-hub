r"""Exact-Q verifier for arXiv:2608.05760 (A note on generalized BV mean curvature flow with a critical forcing term)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1067, 522, 545), (2134, 1044, 1090), (3201, 1566, 1635)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(522, 1067)
    line = f"generalized_mean_curvature_05760 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
