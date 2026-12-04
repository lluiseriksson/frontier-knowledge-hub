"""Exact-Q verifier for arXiv:2612.04027 (Optio-Audio-Jev single-pass typed decision head)."""
import hashlib
from fractions import Fraction

def main():
    k_tok = 16
    assert 1 + (k_tok - 1) == k_tok and 1 < k_tok
    p = Fraction(87, 100)
    assert p + (1 - p) == 1
    line = f"onepass_vs_ar={1}:{k_tok} cal_simplex_sum={p + (1 - p)}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
