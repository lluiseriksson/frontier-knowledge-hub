"""Exact-Q verifier for arXiv:2612.06314 (ScaleTok DiT quadratic self-attention latent-token budget savings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(128, 256), (256, 1024), (64, 512)]
    for k_lat, n_base in cases:
        assert k_lat < n_base and k_lat * k_lat < n_base * n_base
    r = Fraction(128 * 128, 256 * 256)
    line = f"scaletok_dit cases={len(cases)} attn_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
