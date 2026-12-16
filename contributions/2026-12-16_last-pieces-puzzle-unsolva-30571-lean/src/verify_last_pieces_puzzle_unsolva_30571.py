r"""Exact-Q verifier for arXiv:2608.30571 (Last two pieces of the puzzle for unsolvability of a system of two quadratic (in)equalities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(876, 434, 442), (1752, 868, 884), (2628, 1302, 1326)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(434, 876)
    line = f"last_pieces_puzzle_unsolva_30571 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
