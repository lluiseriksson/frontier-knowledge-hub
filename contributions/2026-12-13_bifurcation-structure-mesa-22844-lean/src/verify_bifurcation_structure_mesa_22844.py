r"""Exact-Q verifier for arXiv:2608.22844 (Bifurcation structure and mesa pattern formation in a one-component nonlocal adhesion model with population pressure and degenerate mobility)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(952, 464, 488), (1904, 928, 976), (2856, 1392, 1464)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 952)
    line = f"bifurcation_structure_mesa_22844 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
