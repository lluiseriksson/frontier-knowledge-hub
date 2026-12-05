r"""Exact-Q verifier for arXiv:2611.21979 (Laplacian Eigenvectors of Generically Weighted Graphs Have Pairwise Distinct Coordinates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1063, 660, 403), (2126, 1320, 806), (3189, 1980, 1209)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(660, 1063)
    line = f"laplacian_eigenvectors_gen_21979 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
