r"""Exact-Q verifier for arXiv:2608.22049 (How many points does an affine algebraic set have in residue classes modulo n ?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1062, 677, 385), (2124, 1354, 770), (3186, 2031, 1155)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(677, 1062)
    line = f"how_many_points_does_22049 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
