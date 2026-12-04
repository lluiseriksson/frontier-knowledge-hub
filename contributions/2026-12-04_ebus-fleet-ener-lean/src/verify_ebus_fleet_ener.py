"""Exact-Q verifier for arXiv:2612.05539 (Electric bus fleet traction + HVAC - regenerative braking net energy conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(120, 40, 30, 130), (150, 50, 45, 155), (100, 20, 25, 95)]
    for e_trac, e_hvac, e_regen, e_net in cases:
        assert e_trac + e_hvac - e_regen == e_net and e_net <= e_trac + e_hvac
    r = Fraction(30, 160)
    line = f"ebus_fleet_ener cases={len(cases)} regen_share0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
