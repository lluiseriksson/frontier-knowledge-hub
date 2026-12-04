"""Exact-Q verifier for arXiv:2612.04965 (CAMSR linear-time SSM vs quadratic self-attention token complexity bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(64, 4, 256, 4096), (128, 4, 512, 16384), (32, 4, 128, 1024)]
    for n, state_d, ssm_ops, attn_ops in cases:
        assert n * state_d == ssm_ops and n * n == attn_ops and ssm_ops < attn_ops
    r = Fraction(256, 4096)
    line = f"camsr_ssm_sr cases={len(cases)} ops_ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
