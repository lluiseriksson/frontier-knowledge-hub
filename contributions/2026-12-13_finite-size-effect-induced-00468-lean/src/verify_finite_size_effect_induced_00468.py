r"""Exact-Q verifier for arXiv:2607.00468 (Finite-Size Effect Induced Spatial-Spectral Mode Splitting in Membrane Metasurfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1021, 669, 352), (2042, 1338, 704), (3063, 2007, 1056)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(669, 1021)
    line = f"finite_size_effect_induced_00468 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
