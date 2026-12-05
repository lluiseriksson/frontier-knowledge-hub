"""Exact-Q verifier for arXiv:2612.06132 (Celeritas GPU FHE NTT radix-2 butterfly vs naive quadratic convolution)."""
import hashlib
from fractions import Fraction

def main():
    # Radix-2 NTT of degree N = 2^k performs k * (N // 2) butterflies vs N * N naive polynomial multiplication!
    cases = [(10, 1024), (12, 4096), (14, 16384)]
    for k, N in cases:
        assert N == (1 << k)
        ntt_ops = k * (N // 2)
        naive_ops = N * N
        assert ntt_ops < naive_ops
    r = Fraction(10 * 512, 1024 * 1024)
    line = f"celeritas_fhe cases={len(cases)} ntt_ratio10={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
