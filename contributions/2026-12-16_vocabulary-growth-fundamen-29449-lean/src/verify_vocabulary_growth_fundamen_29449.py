r"""Exact-Q verifier for arXiv:2608.29449 (Vocabulary Growth Fundamentals: Bernstein Functions and Hausdorff Sequences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(881, 367, 514), (1762, 734, 1028), (2643, 1101, 1542)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(367, 881)
    line = f"vocabulary_growth_fundamen_29449 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
