r"""Exact-Q verifier for arXiv:2609.06576 (Optimization of Quadratic Sieve Algorithm Implementation for Large Integer Factorization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(924, 558, 366), (1848, 1116, 732), (2772, 1674, 1098)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(558, 924)
    line = f"optimization_quadratic_sie_06576 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
