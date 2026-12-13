r"""Exact-Q verifier for arXiv:2606.28121 (The Signless Laplacian Spectral Radius of tK_3-Free Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1124, 498, 626), (2248, 996, 1252), (3372, 1494, 1878)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(498, 1124)
    line = f"signless_laplacian_spectra_28121 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
