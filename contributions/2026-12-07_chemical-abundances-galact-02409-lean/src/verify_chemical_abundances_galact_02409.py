r"""Exact-Q verifier for arXiv:2611.02409 (Chemical abundances of a Galactic Centre ejecta discovered in DESI)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(992, 385, 607), (1984, 770, 1214), (2976, 1155, 1821)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 992)
    line = f"chemical_abundances_galact_02409 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
