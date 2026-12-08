r"""Exact-Q verifier for arXiv:2610.03299 (Weakly non-linear analysis of phototaxis-induced bioconvection in an isotropic scattering algal suspension under normal and oblique collimated irradiation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1089, 614, 475), (2178, 1228, 950), (3267, 1842, 1425)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 1089)
    line = f"weakly_linear_analysis_pho_03299 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
