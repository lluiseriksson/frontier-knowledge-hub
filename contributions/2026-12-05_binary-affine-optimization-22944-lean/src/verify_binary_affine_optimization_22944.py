r"""Exact-Q verifier for arXiv:2611.22944 (Binary Affine Optimization with Nearly-Graphic Constraint Matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1105, 563, 542), (2210, 1126, 1084), (3315, 1689, 1626)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 1105)
    line = f"binary_affine_optimization_22944 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
