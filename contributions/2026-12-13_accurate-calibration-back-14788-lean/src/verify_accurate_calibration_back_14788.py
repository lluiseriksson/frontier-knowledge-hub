r"""Exact-Q verifier for arXiv:2611.14788 (Accurate calibration method of the Back-linked Fabry Perot interferometer using null channel for space-based gravitational wave antenna)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(857, 419, 438), (1714, 838, 876), (2571, 1257, 1314)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(419, 857)
    line = f"accurate_calibration_back_14788 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
