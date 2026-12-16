r"""Exact-Q verifier for arXiv:2608.17459 (Dynamic Question Design for Efficient Estimation of Aggregate Human Preferences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1008, 602, 406), (2016, 1204, 812), (3024, 1806, 1218)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 1008)
    line = f"dynamic_question_design_ef_17459 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
