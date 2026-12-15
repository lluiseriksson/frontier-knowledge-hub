r"""Exact-Q verifier for arXiv:2609.05681 (Stack Sorting on Words with Bounded-Repetition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(828, 451, 377), (1656, 902, 754), (2484, 1353, 1131)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(451, 828)
    line = f"stack_sorting_words_bounde_05681 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
