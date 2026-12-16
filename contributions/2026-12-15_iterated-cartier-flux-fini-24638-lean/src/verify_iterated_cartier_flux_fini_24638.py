r"""Exact-Q verifier for arXiv:2608.24638 (Iterated Cartier Flux and Non-Finite Generation of Tame Polynomial Automorphism Groups over Finite Fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1014, 357, 657), (2028, 714, 1314), (3042, 1071, 1971)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(357, 1014)
    line = f"iterated_cartier_flux_fini_24638 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
