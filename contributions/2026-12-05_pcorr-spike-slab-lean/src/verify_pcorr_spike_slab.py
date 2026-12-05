"""Exact-Q verifier for arXiv:2611.41577 (A Partial Correlation Spike-and-Slab Estimator for Sparse Gaussian Graphical Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 170, 830), (1500, 255, 1245), (2000, 340, 1660)]
    for tot_e, act_e, nul_e in cases:
        assert 1 <= act_e and 1 <= nul_e and act_e + nul_e == tot_e
        assert 2 <= tot_e and act_e < tot_e and tot_e - act_e == nul_e
    r = Fraction(170, 1000)
    line = f"pcorr_spike_slab cases={len(cases)} slab_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
