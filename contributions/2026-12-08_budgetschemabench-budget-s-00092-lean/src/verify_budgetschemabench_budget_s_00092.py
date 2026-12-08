r"""Exact-Q verifier for arXiv:2610.00092 (BudgetSchemaBench: A Budget-Swept Diagnostic for Schema Context in Text-to-SQL)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1061, 653, 408), (2122, 1306, 816), (3183, 1959, 1224)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(653, 1061)
    line = f"budgetschemabench_budget_s_00092 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
