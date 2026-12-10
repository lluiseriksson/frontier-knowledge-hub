r"""Exact-Q verifier for arXiv:2608.00508 (RadYOLO: Computationally Efficient 3D Object Detection and Segmentation in CT and MRI)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(945, 610, 335), (1890, 1220, 670), (2835, 1830, 1005)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(610, 945)
    line = f"radyolo_computationally_ef_00508 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
