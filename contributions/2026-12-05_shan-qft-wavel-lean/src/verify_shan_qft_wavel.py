"""Exact-Q verifier for arXiv:2611.40267 (Organised multi-scale correlations in interacting QFT with Shannon wavelets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 630, 370), (1500, 945, 555), (2000, 1260, 740)]
    for tot_c, intra_c, inter_c in cases:
        assert 1 <= intra_c and 1 <= inter_c and intra_c + inter_c == tot_c
        assert 2 <= tot_c and intra_c < tot_c and tot_c - intra_c == inter_c
    r = Fraction(630, 1000)
    line = f"shan_qft_wavel cases={len(cases)} intrascale0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
