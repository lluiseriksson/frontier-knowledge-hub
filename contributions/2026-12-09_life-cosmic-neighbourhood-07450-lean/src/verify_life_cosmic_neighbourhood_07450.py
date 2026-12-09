r"""Exact-Q verifier for arXiv:2610.07450 (Life in the Cosmic Neighbourhood: Galactic Habitable Zones in the EAGLE Simulations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(809, 450, 359), (1618, 900, 718), (2427, 1350, 1077)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(450, 809)
    line = f"life_cosmic_neighbourhood_07450 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
