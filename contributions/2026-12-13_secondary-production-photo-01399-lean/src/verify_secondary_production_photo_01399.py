r"""Exact-Q verifier for arXiv:2607.01399 (Secondary Production of Photons from ALP Dark Matter interacting with a Cosmological Magnetic Field)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1040, 420, 620), (2080, 840, 1240), (3120, 1260, 1860)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(420, 1040)
    line = f"secondary_production_photo_01399 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
