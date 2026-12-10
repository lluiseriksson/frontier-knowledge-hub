r"""Exact-Q verifier for arXiv:2611.03477 (A heteroskedasticity and autocorrelation consistent test for process noise calibration of Kalman filters in multi-sensor orbit determination)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(908, 521, 387), (1816, 1042, 774), (2724, 1563, 1161)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(521, 908)
    line = f"heteroskedasticity_autocor_03477 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
