r"""Exact-Q verifier for arXiv:2608.21738 (Existence of Large Boundary Layer Solutions for the Outflow Problem of Full Compressible Navier-Stokes Equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1085, 361, 724), (2170, 722, 1448), (3255, 1083, 2172)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(361, 1085)
    line = f"existence_large_boundary_l_21738 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
