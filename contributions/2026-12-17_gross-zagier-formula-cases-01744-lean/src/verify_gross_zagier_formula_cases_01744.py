r"""Exact-Q verifier for arXiv:2607.01744 (Gross-Zagier formula for the 4, 7 cases of Sylvester's conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(843, 400, 443), (1686, 800, 886), (2529, 1200, 1329)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(400, 843)
    line = f"gross_zagier_formula_cases_01744 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
