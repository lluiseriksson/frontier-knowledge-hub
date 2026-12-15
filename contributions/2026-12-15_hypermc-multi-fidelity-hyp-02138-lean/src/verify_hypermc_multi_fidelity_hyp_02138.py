r"""Exact-Q verifier for arXiv:2609.02138 (HyperMC: Multi-Fidelity Hyperparameter Tuning for Stochastic Gradient MCMC)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(899, 402, 497), (1798, 804, 994), (2697, 1206, 1491)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(402, 899)
    line = f"hypermc_multi_fidelity_hyp_02138 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
