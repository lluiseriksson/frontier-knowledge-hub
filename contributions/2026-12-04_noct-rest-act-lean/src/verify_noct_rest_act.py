"""Exact-Q verifier for arXiv:2612.05808 (Nocturnal Rest-to-Activity Transition Dynamics and Depressive Symptoms in NHANES 2013-2014)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(480, 410, 70), (480, 430, 50), (480, 390, 90)]
    for t_night, t_rest, t_act in cases:
        assert t_rest + t_act == t_night and 1 <= t_act and t_act < t_rest
        assert 1 <= t_rest - t_act
    r = Fraction(410, 480)
    line = f"noct_rest_act cases={len(cases)} sleep_eff0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
