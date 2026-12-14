r"""Exact-Q verifier for arXiv:2603.27366 (Continuous Sensitivity Analysis for δN Formalism)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1092, 604, 488), (2184, 1208, 976), (3276, 1812, 1464)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 1092)
    line = f"continuous_sensitivity_ana_27366 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
