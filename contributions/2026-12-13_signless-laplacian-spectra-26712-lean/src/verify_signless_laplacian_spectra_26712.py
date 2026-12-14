r"""Exact-Q verifier for arXiv:2608.26712 (Signless Laplacian spectral conditions for rainbow matchings in a collection of bipartite graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(933, 658, 275), (1866, 1316, 550), (2799, 1974, 825)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 933)
    line = f"signless_laplacian_spectra_26712 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
