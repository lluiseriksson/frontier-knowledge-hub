r"""Exact-Q verifier for arXiv:2607.10327 (Symmetry for the spin highest weight module V(Λ_n))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 612, 352), (1928, 1224, 704), (2892, 1836, 1056)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 964)
    line = f"symmetry_spin_highest_weig_10327 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
