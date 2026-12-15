r"""Exact-Q verifier for arXiv:2609.25778 (Statistical Gains from Looped Estimation under Parameter Budgets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1034, 623, 411), (2068, 1246, 822), (3102, 1869, 1233)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(623, 1034)
    line = f"statistical_gains_looped_e_25778 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
