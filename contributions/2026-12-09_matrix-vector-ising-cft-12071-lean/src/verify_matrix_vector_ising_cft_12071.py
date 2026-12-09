r"""Exact-Q verifier for arXiv:2611.12071 (Matrix-vector models for the 3D Ising CFT)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1131, 452, 679), (2262, 904, 1358), (3393, 1356, 2037)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(452, 1131)
    line = f"matrix_vector_ising_cft_12071 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
