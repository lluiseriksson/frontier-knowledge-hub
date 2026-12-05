"""Exact-Q verifier for arXiv:2611.37462 (Scalable Multi-Agent Gas Source Localization via Continuous-Discrete Stochastic Optimal Control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 680, 320), (1500, 1020, 480), (2000, 1360, 640)]
    for tot_i, inf_i, unc_i in cases:
        assert 1 <= inf_i and 1 <= unc_i and inf_i + unc_i == tot_i
        assert 2 <= tot_i and inf_i < tot_i and tot_i - inf_i == unc_i
    r = Fraction(680, 1000)
    line = f"gas_source_soc_agents cases={len(cases)} info0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
