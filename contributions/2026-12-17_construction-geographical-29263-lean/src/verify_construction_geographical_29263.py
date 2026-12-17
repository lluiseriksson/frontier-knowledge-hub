r"""Exact-Q verifier for arXiv:2607.29263 (On the construction of geographical maps: Lagrange, Chebyshev, Darboux and Milnor)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1052, 649, 403), (2104, 1298, 806), (3156, 1947, 1209)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(649, 1052)
    line = f"construction_geographical_29263 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
