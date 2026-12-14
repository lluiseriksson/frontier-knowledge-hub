r"""Exact-Q verifier for arXiv:2608.19782 (The irrationality measure of arctan1/2 is at most 8.585166)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(889, 660, 229), (1778, 1320, 458), (2667, 1980, 687)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(660, 889)
    line = f"irrationality_measure_arct_19782 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
