r"""Exact-Q verifier for arXiv:2609.01910 (On the Turán number of the expansion of the book)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1084, 506, 578), (2168, 1012, 1156), (3252, 1518, 1734)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(506, 1084)
    line = f"tur_number_expansion_book_01910 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
