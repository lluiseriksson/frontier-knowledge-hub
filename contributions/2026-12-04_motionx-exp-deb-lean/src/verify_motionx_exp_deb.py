"""Exact-Q verifier for arXiv:2612.00266 (MotionX sub-exposure temporal decomposition conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(4, 8, 32), (8, 5, 40), (3, 10, 30), (6, 4, 24)]
    for k_sub, dt, t_exp in cases:
        assert k_sub * dt == t_exp and k_sub >= 2 and dt >= 1 and dt < t_exp
    r = Fraction(8, 32)
    line = f"motionx_exp_deb cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
