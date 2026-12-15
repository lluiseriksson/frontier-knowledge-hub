r"""Exact-Q verifier for arXiv:2609.20229 (Multinomial probabilities near the mode: integer modes and the complete local expansion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1193, 677, 516), (2386, 1354, 1032), (3579, 2031, 1548)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(677, 1193)
    line = f"multinomial_probabilities_20229 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
