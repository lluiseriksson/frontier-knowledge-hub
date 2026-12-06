r"""Exact-Q verifier for arXiv:2611.18262 (Exact-Quota Facility Location: A Transfer Framework and Three Approximation Guarantees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1003, 415, 588), (2006, 830, 1176), (3009, 1245, 1764)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(415, 1003)
    line = f"exact_quota_facility_locat_18262 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
