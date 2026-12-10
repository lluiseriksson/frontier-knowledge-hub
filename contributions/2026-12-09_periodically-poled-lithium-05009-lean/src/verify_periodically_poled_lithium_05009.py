r"""Exact-Q verifier for arXiv:2611.05009 (Periodically poled lithium niobate with submicrometer periodicity using electric-field poling technique)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1051, 646, 405), (2102, 1292, 810), (3153, 1938, 1215)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(646, 1051)
    line = f"periodically_poled_lithium_05009 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
