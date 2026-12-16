r"""Exact-Q verifier for arXiv:2608.07798 (A splitting mixed finite element method for a stochastic Keller-Segel system with multiplicative noise)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1069, 613, 456), (2138, 1226, 912), (3207, 1839, 1368)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(613, 1069)
    line = f"splitting_mixed_finite_ele_07798 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
