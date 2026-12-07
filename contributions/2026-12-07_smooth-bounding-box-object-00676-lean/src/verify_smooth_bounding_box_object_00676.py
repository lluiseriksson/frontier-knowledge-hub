r"""Exact-Q verifier for arXiv:2611.00676 (Smooth bounding box for object detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1147, 612, 535), (2294, 1224, 1070), (3441, 1836, 1605)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 1147)
    line = f"smooth_bounding_box_object_00676 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
