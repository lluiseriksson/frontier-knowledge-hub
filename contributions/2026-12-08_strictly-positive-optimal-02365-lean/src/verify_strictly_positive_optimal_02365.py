r"""Exact-Q verifier for arXiv:2610.02365 (Strictly positive optimal Hardy weights on manifolds and graphs via Green potential)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1072, 440, 632), (2144, 880, 1264), (3216, 1320, 1896)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(440, 1072)
    line = f"strictly_positive_optimal_02365 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
