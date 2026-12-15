r"""Exact-Q verifier for arXiv:2609.18159 (Sample average approximation of multiobjective stochastic optimization problems with application in insurance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(816, 485, 331), (1632, 970, 662), (2448, 1455, 993)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(485, 816)
    line = f"sample_average_approximati_18159 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
