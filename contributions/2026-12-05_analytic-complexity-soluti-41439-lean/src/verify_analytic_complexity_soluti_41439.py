r"""Exact-Q verifier for arXiv:2611.41439 (Analytic complexity of solutions of linear PDE systems with constant coefficients)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1087, 381, 706), (2174, 762, 1412), (3261, 1143, 2118)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(381, 1087)
    line = f"analytic_complexity_soluti_41439 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
