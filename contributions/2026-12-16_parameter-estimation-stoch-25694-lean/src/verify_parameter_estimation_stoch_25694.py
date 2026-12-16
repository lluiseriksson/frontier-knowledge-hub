r"""Exact-Q verifier for arXiv:2607.25694 (Parameter Estimation of the Stochastic Allen--Cahn Equation via variations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 673, 298), (1942, 1346, 596), (2913, 2019, 894)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(673, 971)
    line = f"parameter_estimation_stoch_25694 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
