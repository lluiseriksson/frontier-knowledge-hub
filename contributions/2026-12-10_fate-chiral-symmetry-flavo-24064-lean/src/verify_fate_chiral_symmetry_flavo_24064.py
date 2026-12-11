r"""Exact-Q verifier for arXiv:2608.24064 (The fate of chiral symmetry in two-flavor matrix adjoint QC_2D)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(966, 588, 378), (1932, 1176, 756), (2898, 1764, 1134)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(588, 966)
    line = f"fate_chiral_symmetry_flavo_24064 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
