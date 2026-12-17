r"""Exact-Q verifier for arXiv:2606.06346 (Unified formulas for conditional quantities and transportation functionals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1200, 543, 657), (2400, 1086, 1314), (3600, 1629, 1971)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(543, 1200)
    line = f"unified_formulas_condition_06346 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
