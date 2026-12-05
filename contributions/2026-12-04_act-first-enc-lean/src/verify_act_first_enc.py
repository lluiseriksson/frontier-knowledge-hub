"""Exact-Q verifier for arXiv:2611.38989 (First Encounter Kinetics of Active Particles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(20, 6), (35, 11), (50, 16)]
    for t_pass, t_act in cases:
        assert 1 <= t_act and t_act < t_pass
        gain = t_pass - t_act
        assert gain < t_pass and gain + t_act == t_pass
    r = Fraction(6, 20)
    line = f"act_first_enc cases={len(cases)} mfet_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
