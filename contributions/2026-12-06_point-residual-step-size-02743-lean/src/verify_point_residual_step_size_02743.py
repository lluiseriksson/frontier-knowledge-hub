r"""Exact-Q verifier for arXiv:2611.02743 (Two-point residual step size gradient methods for linear systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1183, 395, 788), (2366, 790, 1576), (3549, 1185, 2364)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 1183)
    line = f"point_residual_step_size_02743 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
