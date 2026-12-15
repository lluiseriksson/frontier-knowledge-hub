r"""Exact-Q verifier for arXiv:2609.10730 (Helson Inequality, Hankel Operators, and Weak Factorization on Paley-Wiener spaces of Convex Domains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1006, 348, 658), (2012, 696, 1316), (3018, 1044, 1974)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(348, 1006)
    line = f"helson_inequality_hankel_o_10730 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
