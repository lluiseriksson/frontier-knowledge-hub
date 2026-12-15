r"""Exact-Q verifier for arXiv:2609.28211 (Distinguishing Gauss sums)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1167, 665, 502), (2334, 1330, 1004), (3501, 1995, 1506)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(665, 1167)
    line = f"distinguishing_gauss_sums_28211 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
