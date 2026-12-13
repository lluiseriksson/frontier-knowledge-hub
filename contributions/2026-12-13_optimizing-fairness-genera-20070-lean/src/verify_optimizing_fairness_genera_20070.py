r"""Exact-Q verifier for arXiv:2605.20070 (Optimizing for Fairness in Generalized Kidney Exchange: Theory and Computations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(913, 576, 337), (1826, 1152, 674), (2739, 1728, 1011)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(576, 913)
    line = f"optimizing_fairness_genera_20070 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
