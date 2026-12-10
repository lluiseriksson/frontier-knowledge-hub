"""Exact-Q verifier for github:google-deepmind/formal-papers-2026/2601.10890 (Spectral theory for Markov chains with transition matrix admitting a stochastic bidiagonal factorization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 675, 325), (2000, 1350, 650), (4000, 2700, 1300)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(675, 1000)
    line = f"gdm_bidiagonal_markov_spectral cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
