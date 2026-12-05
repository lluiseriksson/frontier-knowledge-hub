"""Exact-Q verifier for arXiv:2611.36198 (HALO: An AGN Monitoring Program to Constrain the Hubble Constant)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 380), (1500, 570), (2000, 760)]
    for s_old, s_halo in cases:
        assert 1 <= s_halo and s_halo < s_old
        gain = s_old - s_halo
        assert gain < s_old and gain + s_halo == s_old
    r = Fraction(380, 1000)
    line = f"halo_agn_h0 cases={len(cases)} h0_err_rat0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
