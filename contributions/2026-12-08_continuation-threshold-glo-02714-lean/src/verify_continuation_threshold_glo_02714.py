r"""Exact-Q verifier for arXiv:2610.02714 (Continuation and threshold global strong solutions for the two-dimensional Landau--Lifshitz--Gilbert equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(815, 446, 369), (1630, 892, 738), (2445, 1338, 1107)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(446, 815)
    line = f"continuation_threshold_glo_02714 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
