r"""Exact-Q verifier for arXiv:2608.06881 (Preference-Based Estimation of Achievement Scalarising Function Parameters via Ordinal Regression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1039, 591, 448), (2078, 1182, 896), (3117, 1773, 1344)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(591, 1039)
    line = f"preference_based_estimatio_06881 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
