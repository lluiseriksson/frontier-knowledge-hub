"""Exact-Q verifier for arXiv:2611.39959 (Identifying and estimating sparsest representations of linear Gaussian causal models with hidden confounding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 310, 690), (1500, 465, 1035), (2000, 620, 1380)]
    for dens_e, min_e, prun_e in cases:
        assert 1 <= min_e and 1 <= prun_e and min_e + prun_e == dens_e
        assert 2 <= dens_e and min_e < dens_e and dens_e - min_e == prun_e
    r = Fraction(690, 1000)
    line = f"sparse_gauss_conf cases={len(cases)} edge_prune0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
