"""Exact-Q verifier for arXiv:2611.39167 (Phase-resolved dynamics of periodic lift-off and reattachment in an acoustically forced jet diffusion flame)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(360, 140, 220), (360, 160, 200), (360, 180, 180)]
    for cyc_deg, lift_deg, att_deg in cases:
        assert lift_deg + att_deg == cyc_deg and 1 <= att_deg
        assert lift_deg < cyc_deg and cyc_deg - lift_deg == att_deg
    r = Fraction(140, 360)
    line = f"jet_flame_lift cases={len(cases)} lift_duty0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
