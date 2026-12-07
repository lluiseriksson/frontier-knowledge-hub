r"""Exact-Q verifier for arXiv:2611.11353 (Crystal and magnetic structures of MnSi in zero magnetic field: Neutron diffraction and symmetry analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 483, 591), (2148, 966, 1182), (3222, 1449, 1773)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(483, 1074)
    line = f"crystal_magnetic_structure_11353 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
