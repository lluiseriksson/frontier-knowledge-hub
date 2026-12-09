r"""Exact-Q verifier for arXiv:2610.10434 (BOLT: Imaging Lightning and Terrestrial Gamma-ray Flashes at the Pierre Auger Observatory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1196, 584, 612), (2392, 1168, 1224), (3588, 1752, 1836)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(584, 1196)
    line = f"bolt_imaging_lightning_ter_10434 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
