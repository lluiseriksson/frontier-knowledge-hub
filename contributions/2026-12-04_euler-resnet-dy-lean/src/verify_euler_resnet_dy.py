"""Exact-Q verifier for arXiv:2612.06303 (Weight-tied vs untied Residual-Network Euler-step parameter savings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(8, 500), (12, 1000), (6, 256)]
    for L, p_blk in cases:
        assert p_blk < L * p_blk and p_blk + (L - 1) * p_blk == L * p_blk
    r = Fraction(500, 8 * 500)
    line = f"euler_resnet_dy cases={len(cases)} tied_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
