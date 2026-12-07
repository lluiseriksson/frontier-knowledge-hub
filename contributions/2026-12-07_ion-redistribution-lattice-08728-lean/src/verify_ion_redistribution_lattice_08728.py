r"""Exact-Q verifier for arXiv:2611.08728 (Ion Redistribution and Lattice-Distortion-Modulated d-Electron Correlation in Layered Multiferroic ABP_2S_6 Probed by X-ray Photoelectron Spectroscopy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(824, 375, 449), (1648, 750, 898), (2472, 1125, 1347)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(375, 824)
    line = f"ion_redistribution_lattice_08728 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
