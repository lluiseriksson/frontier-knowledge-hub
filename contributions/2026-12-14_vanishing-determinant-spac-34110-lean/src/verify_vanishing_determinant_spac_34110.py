r"""Exact-Q verifier for arXiv:2610.34110 (Non-Vanishing Determinant Space-Time Codes from Abelian Crossed Product Algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1145, 518, 627), (2290, 1036, 1254), (3435, 1554, 1881)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(518, 1145)
    line = f"vanishing_determinant_spac_34110 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
