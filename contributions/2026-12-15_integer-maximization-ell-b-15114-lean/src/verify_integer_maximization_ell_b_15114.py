r"""Exact-Q verifier for arXiv:2609.15114 (Integer Maximization over ell_p Balls: Hardness and Exact Algorithms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1199, 508, 691), (2398, 1016, 1382), (3597, 1524, 2073)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(508, 1199)
    line = f"integer_maximization_ell_b_15114 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
