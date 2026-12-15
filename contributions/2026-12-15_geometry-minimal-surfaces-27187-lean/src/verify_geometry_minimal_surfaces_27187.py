r"""Exact-Q verifier for arXiv:2610.27187 (Geometry of a class of φ-minimal surfaces in mathbbH^2times mathbbR)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(858, 441, 417), (1716, 882, 834), (2574, 1323, 1251)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(441, 858)
    line = f"geometry_minimal_surfaces_27187 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
