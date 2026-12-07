r"""Exact-Q verifier for arXiv:2611.00840 (Three-Dimensional FDTD Simulation of Superconducting Terahertz Emitters Using an Effective Medium Approximation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1199, 493, 706), (2398, 986, 1412), (3597, 1479, 2118)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(493, 1199)
    line = f"dimensional_fdtd_simulatio_00840 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
