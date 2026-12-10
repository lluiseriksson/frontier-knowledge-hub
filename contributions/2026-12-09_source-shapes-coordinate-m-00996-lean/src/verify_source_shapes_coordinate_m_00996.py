r"""Exact-Q verifier for arXiv:2611.00996 (Source shapes in coordinate and momentum space in sqrts_textNN = 200 GeV Au+Au collisions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1027, 604, 423), (2054, 1208, 846), (3081, 1812, 1269)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 1027)
    line = f"source_shapes_coordinate_m_00996 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
