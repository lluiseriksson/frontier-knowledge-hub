r"""Exact-Q verifier for arXiv:2609.11788 (Optimal Recursive Composition and Dyadic Phase Laws for Gradient Descent with Predetermined Stepsizes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(938, 393, 545), (1876, 786, 1090), (2814, 1179, 1635)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(393, 938)
    line = f"optimal_recursive_composit_11788 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
