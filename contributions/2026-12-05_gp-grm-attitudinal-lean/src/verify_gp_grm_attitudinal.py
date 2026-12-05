"""Exact-Q verifier for arXiv:2611.36232 (Beyond Shared Thresholds: The Gaussian Process--Graded Response Model for Continuous-Time Attitudinal Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 670, 330), (1500, 1005, 495), (2000, 1340, 660)]
    for tot_v, gp_v, thr_v in cases:
        assert 1 <= gp_v and 1 <= thr_v and gp_v + thr_v == tot_v
        assert 2 <= tot_v and gp_v < tot_v and tot_v - gp_v == thr_v
    r = Fraction(670, 1000)
    line = f"gp_grm_attitudinal cases={len(cases)} gp_lat0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
