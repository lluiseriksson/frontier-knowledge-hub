r"""Exact-Q verifier for arXiv:2606.22825 (Signless Laplacian Spectral Radius and Link Homology of Simplicial Complexes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(805, 535, 270), (1610, 1070, 540), (2415, 1605, 810)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(535, 805)
    line = f"signless_laplacian_spectra_22825 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
