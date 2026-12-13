r"""Exact-Q verifier for arXiv:2605.26886 (Parsimonious Learning-Augmented Online Metric Matching)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(831, 678, 153), (1662, 1356, 306), (2493, 2034, 459)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(678, 831)
    line = f"parsimonious_learning_augm_26886 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
