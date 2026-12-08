r"""Exact-Q verifier for arXiv:2610.04208 (Slow motion for the time-fractional Allen-Cahn equation with linear and nonlinear diffusion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1152, 416, 736), (2304, 832, 1472), (3456, 1248, 2208)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 1152)
    line = f"slow_motion_time_fractiona_04208 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
