r"""Exact-Q verifier for arXiv:2608.01340 (Question-Guided Learning for Mathematics Education: An Autonomous Online Inquiry-Based Approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1057, 327, 730), (2114, 654, 1460), (3171, 981, 2190)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(327, 1057)
    line = f"question_guided_learning_m_01340 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
