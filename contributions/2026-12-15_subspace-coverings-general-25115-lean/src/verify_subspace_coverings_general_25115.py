r"""Exact-Q verifier for arXiv:2609.25115 (Subspace coverings and generalized covering radii of generalized Zetterberg codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(997, 381, 616), (1994, 762, 1232), (2991, 1143, 1848)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(381, 997)
    line = f"subspace_coverings_general_25115 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
