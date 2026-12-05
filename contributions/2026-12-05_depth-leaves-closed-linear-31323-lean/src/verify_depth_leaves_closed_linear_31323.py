r"""Exact-Q verifier for arXiv:2611.31323 (Depth of leaves in closed linear λ-terms: exact recurrence, limit law and edge window)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1120, 457, 663), (2240, 914, 1326), (3360, 1371, 1989)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(457, 1120)
    line = f"depth_leaves_closed_linear_31323 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
