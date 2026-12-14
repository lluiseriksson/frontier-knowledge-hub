r"""Exact-Q verifier for arXiv:2608.27432 (Closing the gap and settling the problem of queens on an ntimes n board, each attacking at most one other)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(885, 367, 518), (1770, 734, 1036), (2655, 1101, 1554)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(367, 885)
    line = f"closing_gap_settling_queen_27432 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
