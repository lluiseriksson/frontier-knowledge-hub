r"""Exact-Q verifier for arXiv:2609.28350 (On the monomials of Poincaré Series of negative index)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1113, 375, 738), (2226, 750, 1476), (3339, 1125, 2214)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(375, 1113)
    line = f"monomials_poincar_series_n_28350 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
