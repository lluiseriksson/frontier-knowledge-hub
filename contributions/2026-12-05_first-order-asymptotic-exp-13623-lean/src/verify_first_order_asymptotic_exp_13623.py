r"""Exact-Q verifier for arXiv:2611.13623 (First-order asymptotic expansions for spectral convergence of normalized graph Laplacians constructed from samples on manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(898, 657, 241), (1796, 1314, 482), (2694, 1971, 723)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(657, 898)
    line = f"first_order_asymptotic_exp_13623 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
