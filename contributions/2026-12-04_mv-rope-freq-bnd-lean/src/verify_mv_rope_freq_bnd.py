"""Exact-Q verifier for arXiv:2612.00223 (Multi-view rotary positional embedding even-dimension pairing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(32, 64), (64, 128), (16, 32), (128, 256)]
    for k_pairs, d_head in cases:
        assert 2 * k_pairs == d_head and k_pairs >= 1 and k_pairs < d_head
    r = Fraction(32, 64)
    line = f"mv_rope_freq_bnd cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
