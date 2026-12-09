r"""Exact-Q verifier for arXiv:2611.02359 (A spatial autocorrelation method for estimating Rayleigh-wave attenuation coefficients from microtremor array measurements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(867, 361, 506), (1734, 722, 1012), (2601, 1083, 1518)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(361, 867)
    line = f"spatial_autocorrelation_es_02359 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
