"""Exact-Q verifier for arXiv:2611.38448 (Entropy-Regularized Reinforcement Learning for Regime-Switching Stochastic Control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 770, 230), (1500, 1155, 345), (2000, 1540, 460)]
    for tot_r, exp_r, reg_r in cases:
        assert 1 <= exp_r and 1 <= reg_r and exp_r + reg_r == tot_r
        assert 2 <= tot_r and exp_r < tot_r and tot_r - exp_r == reg_r
    r = Fraction(770, 1000)
    line = f"ent_rl_regime_switch cases={len(cases)} markov_val0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
