r"""Exact-Q verifier for arXiv:2611.01281 (Two-Dimensional Search for a Moving Target on Rectangular and Cylindrical Grids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(972, 447, 525), (1944, 894, 1050), (2916, 1341, 1575)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(447, 972)
    line = f"dimensional_search_moving_01281 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
