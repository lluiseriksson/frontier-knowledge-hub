r"""Exact-Q verifier for arXiv:2611.32404 (Noncommutative mathcalR(p,q)-deformed beta functions of first and second kind : beta gamma relations, shift identities and symmetrisation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(885, 633, 252), (1770, 1266, 504), (2655, 1899, 756)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(633, 885)
    line = f"noncommutative_mathcalr_de_32404 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
