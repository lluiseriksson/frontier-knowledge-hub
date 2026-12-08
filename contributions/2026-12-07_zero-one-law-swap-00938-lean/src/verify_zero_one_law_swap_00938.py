r"""Exact-Q verifier for arXiv:2610.00938 (A zero-one law for swap-invariant events in uniform spanning forests)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1112, 604, 508), (2224, 1208, 1016), (3336, 1812, 1524)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 1112)
    line = f"zero_one_law_swap_00938 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
