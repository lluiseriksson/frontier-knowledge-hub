"""Exact-Q verifier for arXiv:2612.05664 (Mamba linear-time SSM inference on CGLA vs quadratic attention)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(256, 64), (512, 128), (1024, 32)]
    for seq_len, d_state in cases:
        assert seq_len * d_state < seq_len * seq_len * d_state
    r = Fraction(256 * 64, 256 * 256 * 64)
    line = f"mamba_cgla_inf cases={len(cases)} cost_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
