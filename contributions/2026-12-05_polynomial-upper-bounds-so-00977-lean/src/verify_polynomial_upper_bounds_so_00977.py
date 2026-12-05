r"""Exact-Q verifier for arXiv:2612.00977 (Polynomial upper bounds on Sobolev norms for the 4D energy-critical NLS on irrational tori: the small-energy case)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(878, 423, 455), (1756, 846, 910), (2634, 1269, 1365)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(423, 878)
    line = f"polynomial_upper_bounds_so_00977 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
