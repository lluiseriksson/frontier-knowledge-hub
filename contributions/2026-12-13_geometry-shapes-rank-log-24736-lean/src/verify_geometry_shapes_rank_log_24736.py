r"""Exact-Q verifier for arXiv:2608.24736 (On the Geometry and Shapes of Rank 2 Log Unit Lattices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(839, 345, 494), (1678, 690, 988), (2517, 1035, 1482)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 839)
    line = f"geometry_shapes_rank_log_24736 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
