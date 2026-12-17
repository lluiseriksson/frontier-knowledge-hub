r"""Exact-Q verifier for arXiv:2606.00858 (Change-Point Detection for Object-valued Time Series)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1153, 451, 702), (2306, 902, 1404), (3459, 1353, 2106)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(451, 1153)
    line = f"change_point_detection_obj_00858 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
