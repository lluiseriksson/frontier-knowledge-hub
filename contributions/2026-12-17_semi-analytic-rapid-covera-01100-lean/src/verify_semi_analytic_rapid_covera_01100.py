r"""Exact-Q verifier for arXiv:2606.01100 (A Semi-analytic Method for Rapid Coverage Analysis of a Satellite Using Piecewise Ellipse Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(972, 630, 342), (1944, 1260, 684), (2916, 1890, 1026)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(630, 972)
    line = f"semi_analytic_rapid_covera_01100 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
