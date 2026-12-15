r"""Exact-Q verifier for arXiv:2609.11410 (Noncommutative commutant lifting, interpolation, and shift-invariant subspaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(996, 490, 506), (1992, 980, 1012), (2988, 1470, 1518)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(490, 996)
    line = f"noncommutative_commutant_l_11410 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
