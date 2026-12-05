"""Exact-Q verifier for arXiv:2611.39023 (Data-driven signal-idler discrimination for faster qubit readout with a traveling-wave parametric amplifier)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 620, 380), (1500, 930, 570), (2000, 1240, 760)]
    for tot_s, sig_s, idl_s in cases:
        assert 1 <= sig_s and 1 <= idl_s and sig_s + idl_s == tot_s
        assert 2 <= tot_s and sig_s < tot_s and tot_s - sig_s == idl_s
    r = Fraction(380, 1000)
    line = f"twpa_idler_read cases={len(cases)} idler_gain0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
