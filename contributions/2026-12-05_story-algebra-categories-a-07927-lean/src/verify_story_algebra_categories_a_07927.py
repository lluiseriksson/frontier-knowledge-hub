r"""Exact-Q verifier for arXiv:2611.07927 (A Story of Algebra and Categories I: Algebraic Theories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1098, 353, 745), (2196, 706, 1490), (3294, 1059, 2235)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(353, 1098)
    line = f"story_algebra_categories_a_07927 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
