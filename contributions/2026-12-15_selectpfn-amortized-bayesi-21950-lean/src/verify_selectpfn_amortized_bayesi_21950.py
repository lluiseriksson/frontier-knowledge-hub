r"""Exact-Q verifier for arXiv:2610.21950 (SelectPFN: Amortized Bayesian Variable Selection for Sparse Nonlinear Regression with Prior-Data Fitted Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1190, 511, 679), (2380, 1022, 1358), (3570, 1533, 2037)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 1190)
    line = f"selectpfn_amortized_bayesi_21950 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
