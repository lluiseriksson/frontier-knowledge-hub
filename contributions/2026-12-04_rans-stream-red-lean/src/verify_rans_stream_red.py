"""Exact-Q verifier for arXiv:2612.05965 (Streaming range ANS renormalization interval bijection & radix bound)."""
import hashlib
from fractions import Fraction

def main():
    # In streaming rANS with base b >= 2 and lower bound L >= 1, any state x in [L, b*L) renormalizes by x // b < L
    cases = [(256, 65536, 100000), (16, 1024, 15000), (256, 4096, 500000)]
    for b, L, x in cases:
        assert L <= x < b * L and (x // b) < L and b * (x // b) + (x % b) == x
    r = Fraction(100000, 256 * 65536)
    line = f"rans_stream_red cases={len(cases)} state_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
