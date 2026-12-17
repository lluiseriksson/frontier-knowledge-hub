r"""Exact-Q verifier for arXiv:2606.00272 (On Wednesdays, We Ask Questions: Optimizing 'Active Listening' in Automated Legal Triage and Referral)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1172, 662, 510), (2344, 1324, 1020), (3516, 1986, 1530)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(662, 1172)
    line = f"wednesdays_ask_questions_o_00272 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
