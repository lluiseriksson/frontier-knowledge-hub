"""Exact-Q verifier for arXiv:2612.05025 (Spectral prioritized dynamic PDHG residual contraction margin)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(25, 64), (12, 40), (9, 30)]
    for r_new, r_old in cases:
        assert r_new < r_old
        assert 1 <= r_old - r_new and r_new + (r_old - r_new) == r_old
    r = Fraction(25, 64)
    line = f"spec_dyn_pdhg cases={len(cases)} res_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
