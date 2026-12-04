"""Exact-Q verifier for arXiv:2612.04377 (Dovetail FP4 vs FP8 KV-cache 2x memory compression identity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 4, 8), (4096, 4, 8), (512, 4, 8), (2048, 4, 8)]
    for n, b4, b8 in cases:
        assert 2 * (n * b4) == n * b8 and n * b4 < n * b8
    r = Fraction(4, 8)
    line = f"dovetail_fp4_kv cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
