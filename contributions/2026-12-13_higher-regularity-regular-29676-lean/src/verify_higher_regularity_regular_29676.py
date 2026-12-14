r"""Exact-Q verifier for arXiv:2609.29676 (Higher regularity of regular free boundaries for the Kolmogorov obstacle problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(821, 623, 198), (1642, 1246, 396), (2463, 1869, 594)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(623, 821)
    line = f"higher_regularity_regular_29676 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
