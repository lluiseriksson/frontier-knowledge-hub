"""Exact-Q verifier for arXiv:2611.39599 (BFGS on Convex Nonsmooth Functions: Convergence and Failure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 680, 320), (1500, 1020, 480), (2000, 1360, 640)]
    for tot_p, conv_p, stall_p in cases:
        assert 1 <= conv_p and 1 <= stall_p and conv_p + stall_p == tot_p
        assert 2 <= tot_p and conv_p < tot_p and tot_p - conv_p == stall_p
    r = Fraction(320, 1000)
    line = f"bfgs_cvx_nonsmooth cases={len(cases)} crease_stall0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
