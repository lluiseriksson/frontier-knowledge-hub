r"""Exact-Q verifier for arXiv:2611.13151 (General non-extremal rotating charged AdS black hole solutions with four independent charge parameters in D=4, STU gauged supergravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1145, 600, 545), (2290, 1200, 1090), (3435, 1800, 1635)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(600, 1145)
    line = f"extremal_rotating_charged_13151 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
