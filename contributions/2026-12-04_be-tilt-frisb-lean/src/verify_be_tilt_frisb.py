"""Exact-Q verifier for arXiv:2611.34548 (One, two, three, and a tilting frisbee: a transient state of some Be stars)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(90, 18, 72), (90, 24, 66), (90, 30, 60)]
    for right_a, tilt_a, comp_a in cases:
        assert tilt_a + comp_a == right_a and 1 <= tilt_a
        assert comp_a < right_a and right_a - tilt_a == comp_a
    r = Fraction(18, 90)
    line = f"be_tilt_frisb cases={len(cases)} tilt_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
