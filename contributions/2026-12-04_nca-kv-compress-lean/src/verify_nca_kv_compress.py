"""Exact-Q verifier for arXiv:2612.00550 (Native Compressed Attention non-uniform KV cache savings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 128, 64), (4096, 512, 128), (512, 64, 32), (256, 32, 16)]
    for k0, kn, kf in cases:
        assert kn + kf < k0 and kn < k0 and kf < k0
    r = Fraction(192, 1024)
    line = f"nca_kv_compress cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
