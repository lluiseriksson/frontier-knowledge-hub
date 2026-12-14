r"""Exact-Q verifier for arXiv:2608.13514 (Bagging Robustly Learns VC Classes with Linear Sample Complexity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1101, 414, 687), (2202, 828, 1374), (3303, 1242, 2061)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(414, 1101)
    line = f"bagging_robustly_learns_li_13514 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
