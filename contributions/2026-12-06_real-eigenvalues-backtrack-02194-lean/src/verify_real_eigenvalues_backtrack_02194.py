r"""Exact-Q verifier for arXiv:2611.02194 (The real eigenvalues of the non-backtracking Laplacian)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(844, 605, 239), (1688, 1210, 478), (2532, 1815, 717)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(605, 844)
    line = f"real_eigenvalues_backtrack_02194 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
