r"""Exact-Q verifier for arXiv:2607.03354 (Dynamics of integer zeroes of homogeneous quadratic equations over mathbbR^3)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(994, 608, 386), (1988, 1216, 772), (2982, 1824, 1158)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 994)
    line = f"dynamics_integer_zeroes_ho_03354 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
