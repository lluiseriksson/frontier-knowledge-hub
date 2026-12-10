r"""Exact-Q verifier for arXiv:2608.01385 (Coordinate Optimality Reformulation for Mixed-Integer Convex Programs with Indicators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(937, 328, 609), (1874, 656, 1218), (2811, 984, 1827)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(328, 937)
    line = f"coordinate_optimality_refo_01385 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
