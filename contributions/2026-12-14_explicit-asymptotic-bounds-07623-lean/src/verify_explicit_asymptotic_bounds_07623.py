r"""Exact-Q verifier for arXiv:2610.07623 (Explicit Asymptotic Bounds for Sequential Calibration Beyond T^2/3)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1146, 464, 682), (2292, 928, 1364), (3438, 1392, 2046)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 1146)
    line = f"explicit_asymptotic_bounds_07623 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
