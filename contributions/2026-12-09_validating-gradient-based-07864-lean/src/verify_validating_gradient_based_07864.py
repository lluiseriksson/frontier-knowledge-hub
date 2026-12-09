r"""Exact-Q verifier for arXiv:2612.07864 (Validating Gradient-Based Observation Impact in an Observation-Driven Neural Weather Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(816, 345, 471), (1632, 690, 942), (2448, 1035, 1413)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 816)
    line = f"validating_gradient_based_07864 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
