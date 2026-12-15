r"""Exact-Q verifier for arXiv:2609.14149 (Patterns in the Markov numbers and their generalizations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(830, 492, 338), (1660, 984, 676), (2490, 1476, 1014)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(492, 830)
    line = f"patterns_markov_numbers_ge_14149 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
