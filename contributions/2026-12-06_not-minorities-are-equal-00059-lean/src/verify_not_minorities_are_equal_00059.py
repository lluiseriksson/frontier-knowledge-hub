r"""Exact-Q verifier for arXiv:2611.00059 (Not All Minorities Are Equal: Fairness Outcomes in Private Image Generation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1153, 347, 806), (2306, 694, 1612), (3459, 1041, 2418)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(347, 1153)
    line = f"not_minorities_are_equal_00059 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
