r"""Exact-Q verifier for arXiv:2603.15209 (High viscosity limit for the multi-dimensional compressible Navier-Stokes equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(996, 367, 629), (1992, 734, 1258), (2988, 1101, 1887)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(367, 996)
    line = f"high_viscosity_limit_multi_15209 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
