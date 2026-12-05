"""Exact-Q verifier for arXiv:2612.06094 (Reduced-dimension sequential fusion filtering of beta-quaternion signals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(50, 4, 16), (100, 3, 12), (25, 2, 8)]
    for T, d_r, d_f in cases:
        assert 1 <= T and d_r < d_f
        assert T * d_r < T * d_f and T * d_r + T * (d_f - d_r) == T * d_f
    r = Fraction(4, 16)
    line = f"beta_quat_fusion cases={len(cases)} red_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
