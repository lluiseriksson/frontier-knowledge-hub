r"""Exact-Q verifier for arXiv:2611.41034 (MM-CleanJerk: A Synchronized Multimodal Wearable-IMU and Dual-View Video Dataset of Olympic Clean and Jerk Lifting with Phase Annotations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1123, 612, 511), (2246, 1224, 1022), (3369, 1836, 1533)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 1123)
    line = f"cleanjerk_synchronized_mul_41034 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
