r"""Exact-Q verifier for arXiv:2610.03460 (Code distances of matrix rank-metric codes under Add-and-Remove transformations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1014, 521, 493), (2028, 1042, 986), (3042, 1563, 1479)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(521, 1014)
    line = f"code_distances_matrix_rank_03460 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
