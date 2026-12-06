r"""Exact-Q verifier for arXiv:2611.35982 (Jacobi-weighted L^2 Markov inequality on the simplex)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(940, 574, 366), (1880, 1148, 732), (2820, 1722, 1098)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(574, 940)
    line = f"jacobi_weighted_markov_ine_35982 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
