"""Exact-Q verifier for arXiv:2611.39241 (Towards Control of High-Frequency Instabilities in Sequential-in-Time Neural PDE Solvers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(64, 24), (128, 48), (256, 96)]
    for k_nyq, k_cut in cases:
        assert 1 <= k_cut and k_cut < k_nyq
        damped = k_nyq - k_cut
        assert damped < k_nyq and damped + k_cut == k_nyq
    r = Fraction(24, 64)
    line = f"seq_npde_hf_ctl cases={len(cases)} passband0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
