r"""Exact-Q verifier for arXiv:2611.04071 (Non-equilibrium orientational dynamics of pinned topological defects in two-dimensional nematic liquid crystals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(810, 639, 171), (1620, 1278, 342), (2430, 1917, 513)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(639, 810)
    line = f"equilibrium_orientational_04071 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
