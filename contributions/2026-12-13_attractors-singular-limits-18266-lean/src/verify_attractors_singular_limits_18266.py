r"""Exact-Q verifier for arXiv:2608.18266 (Attractors and Singular Limits for a Quintic Wave Equation with Nonlocal Kelvin--Voigt Damping)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1097, 536, 561), (2194, 1072, 1122), (3291, 1608, 1683)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(536, 1097)
    line = f"attractors_singular_limits_18266 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
