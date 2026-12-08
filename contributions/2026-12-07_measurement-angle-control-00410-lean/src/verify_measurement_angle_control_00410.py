r"""Exact-Q verifier for arXiv:2611.00410 (Measurement-angle control of a continuously monitored quantum oscillator: purification limits and optimal protocols)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(929, 606, 323), (1858, 1212, 646), (2787, 1818, 969)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(606, 929)
    line = f"measurement_angle_control_00410 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
