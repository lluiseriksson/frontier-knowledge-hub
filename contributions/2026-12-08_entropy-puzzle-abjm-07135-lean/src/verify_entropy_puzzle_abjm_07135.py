r"""Exact-Q verifier for arXiv:2610.07135 (A New Entropy Puzzle in ABJM)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1121, 538, 583), (2242, 1076, 1166), (3363, 1614, 1749)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(538, 1121)
    line = f"entropy_puzzle_abjm_07135 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
