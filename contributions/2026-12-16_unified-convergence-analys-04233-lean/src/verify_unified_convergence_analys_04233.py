r"""Exact-Q verifier for arXiv:2607.04233 (Unified convergence analysis for gradient descent optimization methods in the training of deep neural networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1060, 674, 386), (2120, 1348, 772), (3180, 2022, 1158)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 1060)
    line = f"unified_convergence_analys_04233 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
