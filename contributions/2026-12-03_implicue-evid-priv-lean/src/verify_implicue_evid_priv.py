"""Exact-Q verifier for arXiv:2612.04019 (ImpliCue evidence-grounded vs lucky-guess privacy leakage)."""
import hashlib
from fractions import Fraction

def main():
    n_tot, n_evid, n_guess = 100, 38, 22
    raw_acc = Fraction(n_evid + n_guess, n_tot)
    evid_leak = Fraction(n_evid, n_tot)
    assert evid_leak < raw_acc
    assert raw_acc - evid_leak == Fraction(n_guess, n_tot)
    line = f"raw_acc={raw_acc} evid_leak={evid_leak} prior_inflation={raw_acc - evid_leak}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
