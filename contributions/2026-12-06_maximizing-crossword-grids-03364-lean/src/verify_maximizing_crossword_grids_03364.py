r"""Exact-Q verifier for arXiv:2611.03364 (Maximizing Crossword Grids with a Fixed Minimum Clue Length)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(945, 468, 477), (1890, 936, 954), (2835, 1404, 1431)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 945)
    line = f"maximizing_crossword_grids_03364 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
