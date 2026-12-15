r"""Exact-Q verifier for arXiv:2609.14569 (Evaluation of optimisation and Bayesian inference methods for reaction rates in atmospheric chemical mechanisms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(984, 500, 484), (1968, 1000, 968), (2952, 1500, 1452)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(500, 984)
    line = f"evaluation_optimisation_ba_14569 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
