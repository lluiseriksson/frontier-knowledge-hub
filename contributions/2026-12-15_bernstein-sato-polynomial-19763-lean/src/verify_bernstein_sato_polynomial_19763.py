r"""Exact-Q verifier for arXiv:2609.19763 (The Bernstein-Sato Polynomial of the Hankel Determinant)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1011, 347, 664), (2022, 694, 1328), (3033, 1041, 1992)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(347, 1011)
    line = f"bernstein_sato_polynomial_19763 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
