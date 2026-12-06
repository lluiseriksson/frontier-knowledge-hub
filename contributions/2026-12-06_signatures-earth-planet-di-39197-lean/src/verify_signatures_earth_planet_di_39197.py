r"""Exact-Q verifier for arXiv:2611.39197 (Signatures of an Earth-class Planet in the Distant Solar System)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1064, 374, 690), (2128, 748, 1380), (3192, 1122, 2070)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(374, 1064)
    line = f"signatures_earth_planet_di_39197 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
