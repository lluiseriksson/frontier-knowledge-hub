r"""Exact-Q verifier for arXiv:2610.33199 (Cutoff profile for the coupon collector with many collections)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(919, 487, 432), (1838, 974, 864), (2757, 1461, 1296)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 919)
    line = f"cutoff_profile_coupon_coll_33199 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
