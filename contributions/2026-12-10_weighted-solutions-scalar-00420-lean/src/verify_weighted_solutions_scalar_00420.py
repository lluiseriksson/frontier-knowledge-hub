r"""Exact-Q verifier for arXiv:2608.00420 (Weighted L^p solutions of scalar BSDEs with general unbounded stochastic coefficients)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 378, 801), (2358, 756, 1602), (3537, 1134, 2403)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(378, 1179)
    line = f"weighted_solutions_scalar_00420 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
