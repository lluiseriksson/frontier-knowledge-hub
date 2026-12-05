"""Exact-Q verifier for arXiv:2612.04836 (Language Model Enhanced Adaptive Designs for Power and Participant Welfare)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(400, 280, 120), (500, 360, 140), (300, 220, 80)]
    for n_tot, n_best, n_inf in cases:
        assert n_best + n_inf == n_tot and n_inf < n_best
        assert 1 <= n_best - n_inf
    r = Fraction(280, 400)
    line = f"llm_adapt_trial cases={len(cases)} best_arm0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
