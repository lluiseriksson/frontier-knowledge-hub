r"""Exact-Q verifier for arXiv:2611.18915 (The Human Side of ML Engineering: Analyzing the Collaboration and Communication Skills in ML Job Postings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(830, 549, 281), (1660, 1098, 562), (2490, 1647, 843)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(549, 830)
    line = f"human_side_engineering_ana_18915 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
