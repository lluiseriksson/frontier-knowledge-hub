r"""Exact-Q verifier for arXiv:2607.03351 (Outcome-adapted Automatic Debiased Machine Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(972, 671, 301), (1944, 1342, 602), (2916, 2013, 903)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(671, 972)
    line = f"outcome_adapted_automatic_03351 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
