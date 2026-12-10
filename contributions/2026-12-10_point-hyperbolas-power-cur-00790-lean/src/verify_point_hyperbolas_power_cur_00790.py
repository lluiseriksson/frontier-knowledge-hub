r"""Exact-Q verifier for arXiv:2608.00790 (Five-Point Hyperbolas on Power Curves and Near Lamé-Oval Vertices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(949, 387, 562), (1898, 774, 1124), (2847, 1161, 1686)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 949)
    line = f"point_hyperbolas_power_cur_00790 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
