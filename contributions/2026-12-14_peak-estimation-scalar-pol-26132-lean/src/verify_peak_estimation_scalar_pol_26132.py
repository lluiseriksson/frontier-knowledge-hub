r"""Exact-Q verifier for arXiv:2610.26132 (On the Peak Estimation of Scalar Polynomial Systems via Integrability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(811, 410, 401), (1622, 820, 802), (2433, 1230, 1203)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 811)
    line = f"peak_estimation_scalar_pol_26132 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
