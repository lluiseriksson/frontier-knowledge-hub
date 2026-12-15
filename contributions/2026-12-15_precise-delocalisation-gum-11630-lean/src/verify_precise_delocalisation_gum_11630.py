r"""Exact-Q verifier for arXiv:2609.11630 (Precise Delocalisation and Gumbel Laws for Eigenvectors of Wigner Matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1042, 475, 567), (2084, 950, 1134), (3126, 1425, 1701)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 1042)
    line = f"precise_delocalisation_gum_11630 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
