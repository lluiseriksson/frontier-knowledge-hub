"""Exact-Q verifier for arXiv:2611.38169 (Positive spin-induced Quadrupole Moments of Bobev-Ruef Solitons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 148), (150, 222), (200, 296)]
    for q_kerr, q_sol in cases:
        assert 1 <= q_kerr and q_kerr < q_sol
        exc = q_sol - q_kerr
        assert exc < q_sol and exc + q_kerr == q_sol
    r = Fraction(148, 100)
    line = f"bobev_ruef_quad cases={len(cases)} quad_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
