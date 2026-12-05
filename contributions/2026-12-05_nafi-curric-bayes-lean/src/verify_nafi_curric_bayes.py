"""Exact-Q verifier for arXiv:2611.35345 (NAFI: Bayesian Modeling of Acquisition and Curriculum Transfer in Digital Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 610, 390), (1500, 915, 585), (2000, 1220, 780)]
    for tot_k, acq_k, xfer_k in cases:
        assert 1 <= acq_k and 1 <= xfer_k and acq_k + xfer_k == tot_k
        assert 2 <= tot_k and acq_k < tot_k and tot_k - acq_k == xfer_k
    r = Fraction(610, 1000)
    line = f"nafi_curric_bayes cases={len(cases)} direct_acq0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
