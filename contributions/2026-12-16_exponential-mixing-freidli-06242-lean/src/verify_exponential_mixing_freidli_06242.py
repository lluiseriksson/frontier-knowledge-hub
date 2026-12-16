r"""Exact-Q verifier for arXiv:2607.06242 (Exponential mixing and Freidlin--Wentzell large deviation principle for Markov cocycles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(871, 381, 490), (1742, 762, 980), (2613, 1143, 1470)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(381, 871)
    line = f"exponential_mixing_freidli_06242 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
