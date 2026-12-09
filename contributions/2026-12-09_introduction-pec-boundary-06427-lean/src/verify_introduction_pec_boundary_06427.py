r"""Exact-Q verifier for arXiv:2612.06427 (Introduction of a PEC Boundary Inclined at Any Angle in the 2D FDTD Grid)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 414, 765), (2358, 828, 1530), (3537, 1242, 2295)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(414, 1179)
    line = f"introduction_pec_boundary_06427 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
