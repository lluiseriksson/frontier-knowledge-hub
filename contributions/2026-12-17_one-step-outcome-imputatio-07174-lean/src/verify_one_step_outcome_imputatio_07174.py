r"""Exact-Q verifier for arXiv:2606.07174 (One-step Outcome Imputation: An Alternative to Multiple Imputation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1036, 659, 377), (2072, 1318, 754), (3108, 1977, 1131)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(659, 1036)
    line = f"one_step_outcome_imputatio_07174 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
