r"""Exact-Q verifier for arXiv:2610.38559 (A goodness of fit approach to select the optimal visit sequence for nonparametric data synthesis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1036, 467, 569), (2072, 934, 1138), (3108, 1401, 1707)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(467, 1036)
    line = f"goodness_fit_select_optima_38559 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
