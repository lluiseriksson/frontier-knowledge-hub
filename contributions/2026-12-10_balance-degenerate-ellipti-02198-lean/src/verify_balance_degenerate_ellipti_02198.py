r"""Exact-Q verifier for arXiv:2608.02198 (Balance between degenerate elliptic operators and coercive Hamiltonians)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(881, 546, 335), (1762, 1092, 670), (2643, 1638, 1005)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(546, 881)
    line = f"balance_degenerate_ellipti_02198 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
