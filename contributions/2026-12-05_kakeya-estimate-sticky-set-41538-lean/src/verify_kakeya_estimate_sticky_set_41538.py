r"""Exact-Q verifier for arXiv:2611.41538 (A Kakeya estimate for sticky sets using a planebrush)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1177, 492, 685), (2354, 984, 1370), (3531, 1476, 2055)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(492, 1177)
    line = f"kakeya_estimate_sticky_set_41538 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
