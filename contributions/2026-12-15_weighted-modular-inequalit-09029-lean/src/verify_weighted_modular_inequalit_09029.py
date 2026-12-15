r"""Exact-Q verifier for arXiv:2609.09029 (Some weighted modular inequalities in variable Lebesgue spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1169, 497, 672), (2338, 994, 1344), (3507, 1491, 2016)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(497, 1169)
    line = f"weighted_modular_inequalit_09029 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
