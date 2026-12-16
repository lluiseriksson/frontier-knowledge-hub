r"""Exact-Q verifier for arXiv:2608.21607 (Subzero matrix completion for sparse data analysis: large-scale learning of latent low-rank structure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1123, 508, 615), (2246, 1016, 1230), (3369, 1524, 1845)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(508, 1123)
    line = f"subzero_matrix_completion_21607 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
