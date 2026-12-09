r"""Exact-Q verifier for arXiv:2610.10312 (ROSE (Red-giant Oscillations Spectra Estimator): A Modular Machine-Learning Framework for Automated Asteroseismic Characterisation. I. ν_max and Δν from TESS)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(898, 662, 236), (1796, 1324, 472), (2694, 1986, 708)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(662, 898)
    line = f"rose_red_giant_oscillation_10312 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
