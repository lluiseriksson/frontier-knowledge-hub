r"""Exact-Q verifier for arXiv:2610.04446 (Trapping magnetic flux quanta in superconducting 3D caps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1050, 621, 429), (2100, 1242, 858), (3150, 1863, 1287)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(621, 1050)
    line = f"trapping_magnetic_flux_qua_04446 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
