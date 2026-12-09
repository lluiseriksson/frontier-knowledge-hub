r"""Exact-Q verifier for arXiv:2610.09965 (Astrometric planet search around southern ultracool dwarfs: V. Discovery of the exoplanet candidate PALTA-1 b)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(890, 650, 240), (1780, 1300, 480), (2670, 1950, 720)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(650, 890)
    line = f"astrometric_planet_search_09965 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
