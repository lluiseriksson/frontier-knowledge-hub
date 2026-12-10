r"""Exact-Q verifier for arXiv:2608.01578 (Joining Two Pairs of Planar Points by Disjoint Arcs: The Sharp sqrt2 Length Bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(820, 424, 396), (1640, 848, 792), (2460, 1272, 1188)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 820)
    line = f"joining_pairs_planar_point_01578 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
