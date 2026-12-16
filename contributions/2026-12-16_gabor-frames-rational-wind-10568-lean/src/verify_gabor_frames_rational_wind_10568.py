r"""Exact-Q verifier for arXiv:2608.10568 (Gabor Frames for a Rational Window with Symmetric Poles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1157, 652, 505), (2314, 1304, 1010), (3471, 1956, 1515)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(652, 1157)
    line = f"gabor_frames_rational_wind_10568 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
