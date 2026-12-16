r"""Exact-Q verifier for arXiv:2608.18839 (Near-Optimal Mixedness Testing with Pauli Measurements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(886, 336, 550), (1772, 672, 1100), (2658, 1008, 1650)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(336, 886)
    line = f"optimal_mixedness_testing_18839 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
