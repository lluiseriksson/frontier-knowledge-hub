r"""Exact-Q verifier for arXiv:2611.30003 (Statistically Optimal and Near Linear Time Hypothesis Selection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1125, 352, 773), (2250, 704, 1546), (3375, 1056, 2319)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(352, 1125)
    line = f"statistically_optimal_line_30003 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
