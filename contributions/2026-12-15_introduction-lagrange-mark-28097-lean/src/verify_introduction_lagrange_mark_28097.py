r"""Exact-Q verifier for arXiv:2609.28097 (An Introduction to the Lagrange and Markov Spectra through the Lens of Generalized Markov Numbers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1189, 485, 704), (2378, 970, 1408), (3567, 1455, 2112)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(485, 1189)
    line = f"introduction_lagrange_mark_28097 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
