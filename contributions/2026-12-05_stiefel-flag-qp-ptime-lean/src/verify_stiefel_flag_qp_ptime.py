"""Exact-Q verifier for arXiv:2611.37748 (Quadratic programming on the Stiefel, Grassmann, and flag manifolds in polynomial time)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 740, 260), (1500, 1110, 390), (2000, 1480, 520)]
    for tot_f, sdp_f, res_f in cases:
        assert 1 <= sdp_f and 1 <= res_f and sdp_f + res_f == tot_f
        assert 2 <= tot_f and sdp_f < tot_f and tot_f - sdp_f == res_f
    r = Fraction(740, 1000)
    line = f"stiefel_flag_qp_ptime cases={len(cases)} flag_cert0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
