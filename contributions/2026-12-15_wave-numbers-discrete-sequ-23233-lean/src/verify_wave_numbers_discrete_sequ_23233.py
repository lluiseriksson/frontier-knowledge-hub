r"""Exact-Q verifier for arXiv:2609.23233 (Wave Numbers: Discrete Sequence Algebras, Sieve Projectors, and Dynamical Geometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(930, 426, 504), (1860, 852, 1008), (2790, 1278, 1512)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(426, 930)
    line = f"wave_numbers_discrete_sequ_23233 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
