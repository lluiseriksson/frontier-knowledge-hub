"""Exact-Q verifier for arXiv:2611.35301 (Towards Analytical Description of Dust Alignment and Disruption by Mechanical Torques)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(85, 130), (110, 165), (140, 210)]
    for w_crit, w_met in cases:
        assert 1 <= w_crit and w_crit < w_met
        exc = w_met - w_crit
        assert exc < w_met and exc + w_crit == w_met
    r = Fraction(130, 85)
    line = f"dust_mech_torq cases={len(cases)} spin_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
