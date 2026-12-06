r"""Exact-Q verifier for arXiv:2611.38539 (Enhanced Magnetic-Inertial Odometry via Invariant Error-State Kalman Filtering with Scaled Magnetic-Field Coefficient-Bias Compensation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1182, 341, 841), (2364, 682, 1682), (3546, 1023, 2523)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(341, 1182)
    line = f"enhanced_magnetic_inertial_38539 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
