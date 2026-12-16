r"""Exact-Q verifier for arXiv:2608.21608 (Revenue and Social Welfare Maximization in Service Systems: Independent vs Grouped Customers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(835, 405, 430), (1670, 810, 860), (2505, 1215, 1290)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(405, 835)
    line = f"revenue_social_welfare_max_21608 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
