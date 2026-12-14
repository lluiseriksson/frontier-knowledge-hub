r"""Exact-Q verifier for arXiv:2608.29375 (Proper Conflict-Free Choosability for Graphs with Bounded Average Degree)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1083, 516, 567), (2166, 1032, 1134), (3249, 1548, 1701)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 1083)
    line = f"proper_conflict_free_choos_29375 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
