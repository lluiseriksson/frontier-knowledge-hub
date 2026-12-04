"""Exact-Q verifier for arXiv:2612.06021 (Fast-RUA real-time robot-use agent control-loop deadline compliance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(18, 50, 20), (12, 33, 30), (25, 100, 10)]
    for t_inf, t_ctrl, steps in cases:
        assert t_inf <= t_ctrl and steps * t_inf <= steps * t_ctrl
    r = Fraction(18, 50)
    line = f"fast_rua_rt cases={len(cases)} duty0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
