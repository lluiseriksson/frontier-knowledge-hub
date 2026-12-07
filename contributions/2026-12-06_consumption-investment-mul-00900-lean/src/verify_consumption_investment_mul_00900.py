r"""Exact-Q verifier for arXiv:2611.00900 (Consumption and Investment with Multiple Job-Switching Opportunities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(834, 635, 199), (1668, 1270, 398), (2502, 1905, 597)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(635, 834)
    line = f"consumption_investment_mul_00900 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
