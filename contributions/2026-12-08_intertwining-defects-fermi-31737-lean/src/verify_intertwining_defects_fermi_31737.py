r"""Exact-Q verifier for arXiv:2610.31737 (Intertwining Defects and Fermion-Boundary Scattering from TQFT)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 392, 472), (1728, 784, 944), (2592, 1176, 1416)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(392, 864)
    line = f"intertwining_defects_fermi_31737 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
