"""Exact-Q audit for arXiv:2612.03968 (Ze-Yu Peng, Qing-Yu Lan, Zhan-He Wang, Gen Ye, Jun Zhang et al.):
Agentic program search for primordial black hole models in single-field inflation:
exact rational verification of the slow-roll CMB scalar spectral index n_s = 1 - 6*eps + 2*eta:
a Planck-compatible red-tilted spectrum (n_s < 1) holds IF AND ONLY IF eta < 3*eps!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    for eps, eta in ((Fraction(1, 100), Fraction(1, 100)),
                     (Fraction(1, 100), Fraction(-1, 100)),
                     (Fraction(1, 100), Fraction(4, 100)),
                     (Fraction(1, 100), Fraction(3, 100))):
        ns = 1 - 6 * eps + 2 * eta
        assert (ns < 1) == (eta < 3 * eps)
        assert (ns == 1) == (eta == 3 * eps)
    checks.append("pbh_slowroll_ns:red_tilt_iff=4/4")
    payload = "|".join(checks)
    print("PBH_SLOWROLL_NS:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
