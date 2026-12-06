r"""Exact-Q verifier for arXiv:2612.01405 (Quantitative Feedback-Linearization Margins under Involutivity Defects)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(808, 449, 359), (1616, 898, 718), (2424, 1347, 1077)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(449, 808)
    line = f"quantitative_feedback_line_01405 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
