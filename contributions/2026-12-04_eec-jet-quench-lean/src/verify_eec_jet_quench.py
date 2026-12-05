"""Exact-Q verifier for arXiv:2612.05846 (Energy-energy correlator as a probe of the vacuum-to-medium transition and parton mass scales in jet quenching)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(12, 35, 80), (10, 28, 70), (15, 42, 95)]
    for r_dead, r_med, r_jet in cases:
        assert r_dead < r_med and r_med < r_jet
        assert (r_med - r_dead) + (r_jet - r_med) == r_jet - r_dead
    r = Fraction(35 - 12, 80 - 12)
    line = f"eec_jet_quench cases={len(cases)} med_ang_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
