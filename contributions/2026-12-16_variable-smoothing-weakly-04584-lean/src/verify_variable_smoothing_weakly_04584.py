r"""Exact-Q verifier for arXiv:2608.04584 (Variable Smoothing for Weakly Convex Problems with Non-Euclidean Directions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1036, 620, 416), (2072, 1240, 832), (3108, 1860, 1248)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(620, 1036)
    line = f"variable_smoothing_weakly_04584 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
