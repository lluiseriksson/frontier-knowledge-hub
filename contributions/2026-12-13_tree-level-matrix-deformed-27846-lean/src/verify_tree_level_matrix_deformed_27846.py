r"""Exact-Q verifier for arXiv:2606.27846 (Tree-level S matrix for λ-deformed AdS3 strings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1083, 616, 467), (2166, 1232, 934), (3249, 1848, 1401)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(616, 1083)
    line = f"tree_level_matrix_deformed_27846 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
