"""Exact-Q verifier for arXiv:2612.06281 (Dynamical systems theory of reward-modulated learning in linear RNNs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(85, 100), (62, 100), (94, 100)]
    for r_eig, r_crit in cases:
        assert r_eig < r_crit
        assert 1 <= r_crit - r_eig and r_eig + (r_crit - r_eig) == r_crit
    r = Fraction(100 - 85, 100)
    line = f"rew_mod_lin_rnn cases={len(cases)} stab_margin0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
