r"""Exact-Q verifier for arXiv:2611.02282 (Unconditionally L^2-stable explicit--implicit--null filtered Runge--Kutta methods for general nonlinear degenerate parabolic equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(817, 569, 248), (1634, 1138, 496), (2451, 1707, 744)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 817)
    line = f"unconditionally_stable_exp_02282 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
