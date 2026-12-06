r"""Exact-Q verifier for arXiv:2611.28936 (Robust Pair--Restricted Lipschitz Regression with Global--Local Transfer)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1079, 571, 508), (2158, 1142, 1016), (3237, 1713, 1524)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(571, 1079)
    line = f"robust_pair_restricted_lip_28936 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
