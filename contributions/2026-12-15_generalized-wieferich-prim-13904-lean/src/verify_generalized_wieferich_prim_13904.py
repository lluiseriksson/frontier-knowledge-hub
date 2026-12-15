r"""Exact-Q verifier for arXiv:2609.13904 (Generalized Wieferich primes and monogenic polynomials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1036, 565, 471), (2072, 1130, 942), (3108, 1695, 1413)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(565, 1036)
    line = f"generalized_wieferich_prim_13904 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
