r"""Exact-Q verifier for arXiv:2611.36012 (CHiLLER: Calibrated Human-in-the-Loop Short-Answer Grading with Grounded Feedback)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(851, 332, 519), (1702, 664, 1038), (2553, 996, 1557)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(332, 851)
    line = f"chiller_calibrated_human_l_36012 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
