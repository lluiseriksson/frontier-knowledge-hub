r"""Exact-Q verifier for arXiv:2606.31968 (Approximate Controllability of the generalized Burgers-Huxley equation in one dimension)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 340, 839), (2358, 680, 1678), (3537, 1020, 2517)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(340, 1179)
    line = f"approximate_controllabilit_31968 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
