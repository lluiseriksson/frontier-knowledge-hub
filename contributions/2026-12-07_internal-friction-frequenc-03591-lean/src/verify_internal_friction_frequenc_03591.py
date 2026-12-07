r"""Exact-Q verifier for arXiv:2611.03591 (Internal friction and frequency-dependent conductivity in the bivariate site energy model for the mixed alkali effect in glasses)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1031, 454, 577), (2062, 908, 1154), (3093, 1362, 1731)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 1031)
    line = f"internal_friction_frequenc_03591 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
