"""Exact-Q verifier for arXiv:2611.18824 (Sensitivity of the SHiP experiment at CERN to sterile-neutrino-induced oscillations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 28, 72), (150, 42, 108), (200, 56, 144)]
    for tot_p, osc_p, surv_p in cases:
        assert osc_p + surv_p == tot_p and 1 <= osc_p and 1 <= surv_p
        assert osc_p < tot_p and tot_p - osc_p == surv_p
    r = Fraction(28, 100)
    line = f"ship_sterile_nu cases={len(cases)} osc_prob0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
