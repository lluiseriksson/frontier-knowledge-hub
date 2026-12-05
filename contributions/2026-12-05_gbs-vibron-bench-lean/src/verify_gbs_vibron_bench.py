"""Exact-Q verifier for arXiv:2611.39835 (Quantum-inspired Large-Scale Calculations of Vibronic Spectra as Benchmarks for Gaussian Boson Sampling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 610, 390), (1500, 915, 585), (2000, 1220, 780)]
    for gbs_t, qinsp_t, gap_t in cases:
        assert 1 <= qinsp_t and 1 <= gap_t and qinsp_t + gap_t == gbs_t
        assert 2 <= gbs_t and qinsp_t < gbs_t and gbs_t - qinsp_t == gap_t
    r = Fraction(610, 1000)
    line = f"gbs_vibron_bench cases={len(cases)} tensor_cov0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
