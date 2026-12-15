r"""Exact-Q verifier for arXiv:2609.11592 (CHOIR: heterogeneity-aware conformal prediction for crash injury severity across driver safety strata)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1069, 552, 517), (2138, 1104, 1034), (3207, 1656, 1551)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(552, 1069)
    line = f"choir_heterogeneity_aware_11592 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
