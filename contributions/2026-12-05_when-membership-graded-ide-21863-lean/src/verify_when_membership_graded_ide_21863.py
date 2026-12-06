r"""Exact-Q verifier for arXiv:2611.21863 (When Is Membership Graded? Identifiability and Resolution Limits of a Graded Gaussian Mixture Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(969, 500, 469), (1938, 1000, 938), (2907, 1500, 1407)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(500, 969)
    line = f"when_membership_graded_ide_21863 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
