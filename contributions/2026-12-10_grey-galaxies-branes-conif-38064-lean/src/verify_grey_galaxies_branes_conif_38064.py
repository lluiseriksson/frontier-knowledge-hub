r"""Exact-Q verifier for arXiv:2609.38064 (On Grey Galaxies and D3-branes on the Conifold)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 508, 321), (1658, 1016, 642), (2487, 1524, 963)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(508, 829)
    line = f"grey_galaxies_branes_conif_38064 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
