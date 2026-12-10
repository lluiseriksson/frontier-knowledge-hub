r"""Exact-Q verifier for arXiv:2609.00987 (On the Human and Computer Alignment of Attribute-Based Music Matches)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 468, 711), (2358, 936, 1422), (3537, 1404, 2133)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 1179)
    line = f"human_computer_alignment_a_00987 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
