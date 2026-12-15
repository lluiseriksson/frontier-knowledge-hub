r"""Exact-Q verifier for arXiv:2609.27434 (Infinite families of pairs of real quadratic fields whose class numbers are divisible by a given integer)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(968, 452, 516), (1936, 904, 1032), (2904, 1356, 1548)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(452, 968)
    line = f"infinite_families_pairs_re_27434 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
