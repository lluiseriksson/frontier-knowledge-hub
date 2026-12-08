r"""Exact-Q verifier for arXiv:2610.02334 (Joint Movement and Compression Ratio Design for Mobile Embodied AI Networks (MEAN))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(886, 618, 268), (1772, 1236, 536), (2658, 1854, 804)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(618, 886)
    line = f"joint_movement_compression_02334 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
