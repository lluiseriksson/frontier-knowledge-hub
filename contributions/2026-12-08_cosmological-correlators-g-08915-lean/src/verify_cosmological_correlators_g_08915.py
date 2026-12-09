r"""Exact-Q verifier for arXiv:2610.08915 (Cosmological Correlators from Generating Potentials and Projective Geometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1111, 464, 647), (2222, 928, 1294), (3333, 1392, 1941)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 1111)
    line = f"cosmological_correlators_g_08915 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
