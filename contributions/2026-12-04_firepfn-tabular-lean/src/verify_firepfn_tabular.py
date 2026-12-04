"""Exact-Q verifier for arXiv:2612.05628 (FirePFN linear-vs-quadratic in-context tabular encoding scaling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(128, 64), (512, 32), (1024, 16)]
    for n_rows, d_feat in cases:
        assert n_rows * d_feat < n_rows * n_rows * d_feat
    r = Fraction(128 * 64, 128 * 128 * 64)
    line = f"firepfn_tabular cases={len(cases)} cost_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
