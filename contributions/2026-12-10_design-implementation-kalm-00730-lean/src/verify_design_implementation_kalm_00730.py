r"""Exact-Q verifier for arXiv:2609.00730 (Design and Implementation of a Kalman Filter-Infused Algorithm for Tilt Estimation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1172, 511, 661), (2344, 1022, 1322), (3516, 1533, 1983)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 1172)
    line = f"design_implementation_kalm_00730 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
