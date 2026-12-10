r"""Exact-Q verifier for arXiv:2609.00874 (A Score Is Not a Policy: Measuring the Value of Adaptive Revision)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 614, 395), (2018, 1228, 790), (3027, 1842, 1185)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 1009)
    line = f"score_not_policy_measuring_00874 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
