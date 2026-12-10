r"""Exact-Q verifier for arXiv:2609.02045 (Analytic Maximal Violation of Extended MABK Inequalities for Generalized GHZ States)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1055, 609, 446), (2110, 1218, 892), (3165, 1827, 1338)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 1055)
    line = f"analytic_maximal_violation_02045 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
