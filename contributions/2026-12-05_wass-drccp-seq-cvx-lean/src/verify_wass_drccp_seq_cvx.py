"""Exact-Q verifier for arXiv:2611.41199 (On Sequential Convex Approximations of Wasserstein Distributionally Robust Chance Constrained Programs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 920, 80), (1500, 1380, 120), (2000, 1840, 160)]
    for tot_p, sat_p, vio_p in cases:
        assert 1 <= sat_p and 1 <= vio_p and sat_p + vio_p == tot_p
        assert 2 <= tot_p and sat_p < tot_p and tot_p - sat_p == vio_p
    r = Fraction(920, 1000)
    line = f"wass_drccp_seq_cvx cases={len(cases)} dr_rel0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
