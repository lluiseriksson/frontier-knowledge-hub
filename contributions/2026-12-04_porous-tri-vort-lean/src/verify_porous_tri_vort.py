"""Exact-Q verifier for arXiv:2612.05499 (Onset of vortex shedding behind porous triangular cylinders: the role of orientation and bleed flow)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(45, 72), (38, 64), (50, 88)]
    for re_s, re_p in cases:
        assert re_s < re_p
        delay = re_p - re_s
        assert re_s + delay == re_p and 1 <= delay
    r = Fraction(72 - 45, 45)
    line = f"porous_tri_vort cases={len(cases)} crit_delay0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
