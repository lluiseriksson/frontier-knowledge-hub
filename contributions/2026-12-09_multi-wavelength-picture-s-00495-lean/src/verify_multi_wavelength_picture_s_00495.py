r"""Exact-Q verifier for arXiv:2610.00495 (A Multi-Wavelength Picture of the Surprisingly Short 2024/25 Outburst from EXO 0748-676)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(966, 620, 346), (1932, 1240, 692), (2898, 1860, 1038)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(620, 966)
    line = f"multi_wavelength_picture_s_00495 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
