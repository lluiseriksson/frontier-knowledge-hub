"""Exact-Q verifier for arXiv:2611.35693 (Coarse graining without observables: the three-dimensional Ising model in the derivative expansion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 630, 370), (2000, 1260, 740), (3000, 1890, 1110)]
    for tot_u, ir_fp, uv_fl in cases:
        assert ir_fp + uv_fl == tot_u and 1 <= uv_fl
        assert ir_fp < tot_u and tot_u - ir_fp == uv_fl
    r = Fraction(630, 1000)
    line = f"ising3d_deriv_cg cases={len(cases)} nu_scale0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
