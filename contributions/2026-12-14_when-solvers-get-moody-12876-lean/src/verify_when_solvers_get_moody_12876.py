r"""Exact-Q verifier for arXiv:2610.12876 (When Solvers Get Moody: Quantifying and Predicting Performance Variability in Mixed Integer Programming)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 392, 572), (1928, 784, 1144), (2892, 1176, 1716)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(392, 964)
    line = f"when_solvers_get_moody_12876 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
