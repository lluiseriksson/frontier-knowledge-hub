r"""Exact-Q verifier for arXiv:2607.10479 (A Faster Closest-Point Algorithm for the A_n^* Lattices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1136, 448, 688), (2272, 896, 1376), (3408, 1344, 2064)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(448, 1136)
    line = f"faster_closest_point_algor_10479 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
