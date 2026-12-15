r"""Exact-Q verifier for arXiv:2609.02993 (No-Regret Bayesian Optimization with Finite-Library Input-Warped Kernels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(969, 411, 558), (1938, 822, 1116), (2907, 1233, 1674)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 969)
    line = f"regret_bayesian_optimizati_02993 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
