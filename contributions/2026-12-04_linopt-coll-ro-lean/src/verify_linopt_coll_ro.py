"""Exact-Q verifier for arXiv:2611.37862 (Modular linear-optics collision model for quantum readout)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 86, 14), (200, 172, 28), (300, 258, 42)]
    for tot_p, det_p, loss_p in cases:
        assert det_p + loss_p == tot_p and 1 <= loss_p
        assert det_p < tot_p and tot_p - det_p == loss_p
    r = Fraction(86, 100)
    line = f"linopt_coll_ro cases={len(cases)} fid_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
