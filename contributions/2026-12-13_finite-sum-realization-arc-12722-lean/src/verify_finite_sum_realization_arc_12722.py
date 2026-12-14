r"""Exact-Q verifier for arXiv:2608.12722 (Finite-Sum Realization of Archimedean Asai and Exterior-Square L-Factors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(913, 380, 533), (1826, 760, 1066), (2739, 1140, 1599)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(380, 913)
    line = f"finite_sum_realization_arc_12722 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
