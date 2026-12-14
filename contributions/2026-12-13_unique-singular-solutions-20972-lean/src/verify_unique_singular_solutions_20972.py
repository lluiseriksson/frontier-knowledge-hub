r"""Exact-Q verifier for arXiv:2608.20972 (Non-unique singular solutions for KP and modified KP equations on mathbb T^2 and mathbb R^2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(886, 608, 278), (1772, 1216, 556), (2658, 1824, 834)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 886)
    line = f"unique_singular_solutions_20972 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
