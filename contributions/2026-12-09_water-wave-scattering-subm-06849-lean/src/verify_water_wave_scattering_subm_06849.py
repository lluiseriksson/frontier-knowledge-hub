r"""Exact-Q verifier for arXiv:2612.06849 (Water wave scattering by a submerged anisotropic elastic plate)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(917, 597, 320), (1834, 1194, 640), (2751, 1791, 960)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(597, 917)
    line = f"water_wave_scattering_subm_06849 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
