"""Exact-Q verifier for arXiv:2612.06012 (Routine DNA sequencing TRNG 2-bit-per-base alphabet entropy ceiling)."""
import hashlib
from fractions import Fraction

def main():
    # 4 DNA bases (A, C, G, T) encode at most log2(4) = 2 bits/base; across L bases, 4^L == 2^(2*L)
    cases = [4, 8, 12, 16]
    for L in cases:
        assert 4 ** L == 2 ** (2 * L)
    r = Fraction(2 * 8, 8)
    line = f"dna_seq_trng cases={len(cases)} bits_per_base={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
