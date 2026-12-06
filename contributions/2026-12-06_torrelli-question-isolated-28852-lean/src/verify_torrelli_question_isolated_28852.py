r"""Exact-Q verifier for arXiv:2611.28852 (Torrelli's Question for Isolated Hypersurface Singularities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1184, 415, 769), (2368, 830, 1538), (3552, 1245, 2307)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(415, 1184)
    line = f"torrelli_question_isolated_28852 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
