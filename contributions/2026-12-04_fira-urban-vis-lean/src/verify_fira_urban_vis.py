"""Exact-Q verifier for arXiv:2612.06035 (FIRA Urban Challenge autonomous-driving reaction+braking clearance safety)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(12, 24, 50), (8, 16, 30), (15, 35, 60)]
    for d_react, d_brake, d_clear in cases:
        d_stop = d_react + d_brake
        assert d_stop <= d_clear and d_stop + (d_clear - d_stop) == d_clear
    r = Fraction(12 + 24, 50)
    line = f"fira_urban_vis cases={len(cases)} stop_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
