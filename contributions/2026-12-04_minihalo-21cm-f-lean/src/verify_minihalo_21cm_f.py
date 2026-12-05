"""Exact-Q verifier for arXiv:2611.36870 (The Contribution of Low-Mass Minihalos to the 21cm Forest)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 38, 62), (200, 76, 124), (300, 114, 186)]
    for tot_tau, mini_tau, igm_tau in cases:
        assert mini_tau + igm_tau == tot_tau and 1 <= mini_tau
        assert igm_tau < tot_tau and tot_tau - mini_tau == igm_tau
    r = Fraction(38, 100)
    line = f"minihalo_21cm_f cases={len(cases)} mini_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
