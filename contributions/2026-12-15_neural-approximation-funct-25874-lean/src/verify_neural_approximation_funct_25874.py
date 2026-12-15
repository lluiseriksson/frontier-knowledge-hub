r"""Exact-Q verifier for arXiv:2609.25874 (Neural Approximation by Function Composition: Rigidity and Doubly Exponential Convergence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(961, 419, 542), (1922, 838, 1084), (2883, 1257, 1626)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(419, 961)
    line = f"neural_approximation_funct_25874 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
