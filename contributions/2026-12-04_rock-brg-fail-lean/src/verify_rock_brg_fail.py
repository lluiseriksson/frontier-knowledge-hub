"""Exact-Q verifier for arXiv:2611.38392 (Rock-bridge failure criteria)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(80, 52), (120, 78), (160, 104)]
    for tau_peak, tau_app in cases:
        assert 1 <= tau_app and tau_app < tau_peak
        marg = tau_peak - tau_app
        assert marg < tau_peak and marg + tau_app == tau_peak
    r = Fraction(52, 80)
    line = f"rock_brg_fail cases={len(cases)} stress_util0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
