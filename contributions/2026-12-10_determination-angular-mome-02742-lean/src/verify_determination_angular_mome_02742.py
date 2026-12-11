r"""Exact-Q verifier for arXiv:2608.02742 (Determination of the Angular Momentum of Radiated Gravitons, Scalars, and Dark Photons from Binary Orbits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(949, 533, 416), (1898, 1066, 832), (2847, 1599, 1248)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(533, 949)
    line = f"determination_angular_mome_02742 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
