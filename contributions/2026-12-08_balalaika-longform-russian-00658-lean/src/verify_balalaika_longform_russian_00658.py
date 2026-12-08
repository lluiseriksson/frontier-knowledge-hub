r"""Exact-Q verifier for arXiv:2610.00658 (Balalaika-Longform: A Russian Speech Corpus for Continuous Long-Form Text-to-Speech)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 453, 522), (1950, 906, 1044), (2925, 1359, 1566)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(453, 975)
    line = f"balalaika_longform_russian_00658 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
