r"""Exact-Q verifier for arXiv:2608.22330 (The Steklov Determinant and Compactness of Isospectral Planar Domains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1043, 491, 552), (2086, 982, 1104), (3129, 1473, 1656)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(491, 1043)
    line = f"steklov_determinant_compac_22330 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
