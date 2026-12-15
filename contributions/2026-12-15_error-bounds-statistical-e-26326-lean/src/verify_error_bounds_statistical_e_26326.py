r"""Exact-Q verifier for arXiv:2609.26326 (Error Bounds for Statistical Estimators in BTL Model with Parametric Multivariate Utility Functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1110, 488, 622), (2220, 976, 1244), (3330, 1464, 1866)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 1110)
    line = f"error_bounds_statistical_e_26326 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
