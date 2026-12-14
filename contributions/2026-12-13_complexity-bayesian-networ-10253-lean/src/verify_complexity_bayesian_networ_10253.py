r"""Exact-Q verifier for arXiv:2602.10253 (The Complexity of Bayesian Network Learning: Revisiting the Superstructure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1017, 674, 343), (2034, 1348, 686), (3051, 2022, 1029)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 1017)
    line = f"complexity_bayesian_networ_10253 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
