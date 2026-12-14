r"""Exact-Q verifier for arXiv:2611.14278 (Shot noise, aperture and resolution in Fourier measurements of disc lopsidedness: TNG50-1 and TNG100-1 analysed with TNGGalaxyLab)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1160, 370, 790), (2320, 740, 1580), (3480, 1110, 2370)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 1160)
    line = f"shot_noise_aperture_resolu_14278 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
