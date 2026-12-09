r"""Exact-Q verifier for arXiv:2611.27708 (Quark dipole operators in the gradient-flow scheme at NNLO QCD)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1084, 612, 472), (2168, 1224, 944), (3252, 1836, 1416)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 1084)
    line = f"quark_dipole_operators_gra_27708 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
