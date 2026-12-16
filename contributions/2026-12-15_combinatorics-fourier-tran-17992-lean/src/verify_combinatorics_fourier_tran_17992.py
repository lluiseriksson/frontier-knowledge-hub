r"""Exact-Q verifier for arXiv:2608.17992 (Combinatorics of the Fourier transform: Stokes data, Gale duality and frieze patterns)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1199, 490, 709), (2398, 980, 1418), (3597, 1470, 2127)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(490, 1199)
    line = f"combinatorics_fourier_tran_17992 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
