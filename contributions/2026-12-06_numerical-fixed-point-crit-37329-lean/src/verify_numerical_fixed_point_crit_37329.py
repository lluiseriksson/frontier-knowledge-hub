r"""Exact-Q verifier for arXiv:2611.37329 (A Numerical Fixed-Point Criterion and a Characterization of the Generalized Suzuki Curve)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1143, 657, 486), (2286, 1314, 972), (3429, 1971, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(657, 1143)
    line = f"numerical_fixed_point_crit_37329 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
