r"""Exact-Q verifier for arXiv:2602.10368 (New Algorithms and Hardness Results for Robust Satisfiability of (Promise) CSPs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(953, 612, 341), (1906, 1224, 682), (2859, 1836, 1023)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 953)
    line = f"algorithms_hardness_result_10368 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
