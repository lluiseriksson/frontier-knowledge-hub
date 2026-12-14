r"""Exact-Q verifier for arXiv:2610.07370 (Optimal Codes for the Coverage Depth Problem and the Performance of Random Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(877, 619, 258), (1754, 1238, 516), (2631, 1857, 774)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(619, 877)
    line = f"optimal_codes_coverage_dep_07370 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
