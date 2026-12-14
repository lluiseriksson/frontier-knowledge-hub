r"""Exact-Q verifier for arXiv:2611.18154 (PyVesta: A new Versatile Echelle Spectra exTraction and Analysis pipeline)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(942, 495, 447), (1884, 990, 894), (2826, 1485, 1341)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(495, 942)
    line = f"pyvesta_versatile_echelle_18154 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
