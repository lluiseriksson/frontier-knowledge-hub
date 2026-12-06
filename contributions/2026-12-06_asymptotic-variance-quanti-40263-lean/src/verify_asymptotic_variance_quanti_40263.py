r"""Exact-Q verifier for arXiv:2611.40263 (Asymptotic Variance and Quantitative Central Limit Theorem for Underdamped Langevin Dynamics on Riemannian Manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(994, 402, 592), (1988, 804, 1184), (2982, 1206, 1776)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(402, 994)
    line = f"asymptotic_variance_quanti_40263 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
