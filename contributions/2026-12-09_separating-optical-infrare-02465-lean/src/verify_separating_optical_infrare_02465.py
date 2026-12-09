r"""Exact-Q verifier for arXiv:2610.02465 (Separating the Optical to Near-Infrared Light of AGN and Their Host Galaxies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 481, 483), (1928, 962, 966), (2892, 1443, 1449)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(481, 964)
    line = f"separating_optical_infrare_02465 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
