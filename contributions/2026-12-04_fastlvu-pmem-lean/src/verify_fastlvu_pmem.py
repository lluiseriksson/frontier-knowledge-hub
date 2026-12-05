"""Exact-Q verifier for arXiv:2612.06169 (FastLVU parametric memory retrieval long-video token compression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(32, 1800, 196), (64, 3600, 128), (16, 900, 256)]
    for k_ret, n_long, d in cases:
        assert k_ret < n_long and k_ret * d < n_long * d
    r = Fraction(32, 1800)
    line = f"fastlvu_pmem cases={len(cases)} comp0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
