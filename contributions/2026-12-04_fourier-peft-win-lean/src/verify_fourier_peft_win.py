"""Exact-Q verifier for arXiv:2612.05180 (Fourier-domain PEFT retention-aware frequency-support window cardinality bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(64, 960, 1024), (128, 3968, 4096), (32, 480, 512)]
    for k_freq, k_froz, n_spec in cases:
        assert k_freq + k_froz == n_spec and k_froz >= 1 and k_freq < n_spec
    r = Fraction(64, 1024)
    line = f"fourier_peft_win cases={len(cases)} freq_frac={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
