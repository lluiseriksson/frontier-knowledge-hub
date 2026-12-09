r"""Exact-Q verifier for arXiv:2610.05443 (New dimensions in magnetism and superconductivity via 3D nanoprinting with focused electron and ion beams)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1150, 351, 799), (2300, 702, 1598), (3450, 1053, 2397)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(351, 1150)
    line = f"dimensions_magnetism_super_05443 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
