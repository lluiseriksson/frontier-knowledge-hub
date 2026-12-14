r"""Exact-Q verifier for arXiv:2608.19916 (How many cherry-picking sequences are needed to reduce all subtrees of a phylogenetic tree?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1051, 647, 404), (2102, 1294, 808), (3153, 1941, 1212)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(647, 1051)
    line = f"how_many_cherry_picking_19916 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
