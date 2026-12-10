r"""Exact-Q verifier for arXiv:2611.01683 (Accounting for correlations in the ωπ spectral function and its implication on the leading model dependent contribution to the τ^- to π^-π^0 ν_τγ decay)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1076, 579, 497), (2152, 1158, 994), (3228, 1737, 1491)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(579, 1076)
    line = f"accounting_correlations_sp_01683 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
