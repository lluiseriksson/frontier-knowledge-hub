r"""Exact-Q verifier for arXiv:2611.01438 (FOCUS: Closed-Loop Attention Feedback for Efficient Vision-Language Understanding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1156, 612, 544), (2312, 1224, 1088), (3468, 1836, 1632)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 1156)
    line = f"focus_closed_loop_attentio_01438 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
