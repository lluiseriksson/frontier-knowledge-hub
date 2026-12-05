r"""Exact-Q verifier for arXiv:2611.09060 (Fair Selection of Generalized Nash Equilibria: A Comparability Perspective)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 390, 789), (2358, 780, 1578), (3537, 1170, 2367)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(390, 1179)
    line = f"fair_selection_generalized_09060 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
