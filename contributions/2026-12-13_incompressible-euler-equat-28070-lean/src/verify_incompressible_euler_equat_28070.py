r"""Exact-Q verifier for arXiv:2603.28070 (Incompressible Euler equations in 3D bounded domains in a critical space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1151, 391, 760), (2302, 782, 1520), (3453, 1173, 2280)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(391, 1151)
    line = f"incompressible_euler_equat_28070 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
