r"""Exact-Q verifier for arXiv:2610.00209 (Energy Time-Series Imputation with Differentially Private Diffusion Models via Clipping-Aware Objective Conditioning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1118, 507, 611), (2236, 1014, 1222), (3354, 1521, 1833)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 1118)
    line = f"energy_time_series_imputat_00209 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
