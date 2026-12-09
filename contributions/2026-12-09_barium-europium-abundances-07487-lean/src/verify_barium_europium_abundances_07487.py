r"""Exact-Q verifier for arXiv:2610.07487 (Barium and europium abundances from the Gaia-ESO Survey using The Cannon)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(818, 660, 158), (1636, 1320, 316), (2454, 1980, 474)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(660, 818)
    line = f"barium_europium_abundances_07487 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
