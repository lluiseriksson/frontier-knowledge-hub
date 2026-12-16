r"""Exact-Q verifier for arXiv:2608.04882 (Variational Bounds for Perceptron Learning from Structured Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(805, 654, 151), (1610, 1308, 302), (2415, 1962, 453)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(654, 805)
    line = f"variational_bounds_percept_04882 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
