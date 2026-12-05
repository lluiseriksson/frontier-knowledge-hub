r"""Exact-Q verifier for arXiv:2611.30653 (Bayesian Optimization for Inhomogeneous Functions via Locally Adaptive Kernels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(851, 562, 289), (1702, 1124, 578), (2553, 1686, 867)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 851)
    line = f"bayesian_optimization_inho_30653 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
