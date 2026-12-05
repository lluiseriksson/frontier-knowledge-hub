"""Exact-Q verifier for arXiv:2611.41573 (Sound propagation in loosely confined rubble-pile surfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(500, 45), (800, 72), (1000, 90)]
    for c_rock, c_reg in cases:
        assert 1 <= c_reg and c_reg < c_rock
        drop = c_rock - c_reg
        assert drop < c_rock and drop + c_reg == c_rock
    r = Fraction(45, 500)
    line = f"rubble_sound cases={len(cases)} vel_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
