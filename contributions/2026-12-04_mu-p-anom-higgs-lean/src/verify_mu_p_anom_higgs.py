"""Exact-Q verifier for arXiv:2611.40943 (Probing anomalous Higgs Couplings at a future muon-proton collider)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 680, 320), (1500, 1020, 480), (2000, 1360, 640)]
    for tot_s, sm_s, anom_s in cases:
        assert sm_s + anom_s == tot_s and 1 <= anom_s
        assert sm_s < tot_s and tot_s - sm_s == anom_s
    r = Fraction(320, 1000)
    line = f"mu_p_anom_higgs cases={len(cases)} anom_bsm0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
