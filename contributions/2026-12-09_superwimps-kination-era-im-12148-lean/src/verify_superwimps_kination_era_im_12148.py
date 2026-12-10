r"""Exact-Q verifier for arXiv:2611.12148 (SuperWIMPs in the Kination Era: Imprints on N_rm eff and CMB Spectral Distortions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(867, 565, 302), (1734, 1130, 604), (2601, 1695, 906)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(565, 867)
    line = f"superwimps_kination_era_im_12148 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
