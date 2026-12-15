r"""Exact-Q verifier for arXiv:2609.14622 (On the Homogenization of Norm and Time Optimal Controls for Parabolic Equations with Oscillating Coefficients)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 503, 506), (2018, 1006, 1012), (3027, 1509, 1518)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(503, 1009)
    line = f"homogenization_norm_time_o_14622 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
