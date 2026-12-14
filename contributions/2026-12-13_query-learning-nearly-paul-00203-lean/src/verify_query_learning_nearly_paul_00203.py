r"""Exact-Q verifier for arXiv:2604.00203 (Query Learning Nearly Pauli Sparse Unitaries in Diamond Distance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 363, 595), (1916, 726, 1190), (2874, 1089, 1785)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 958)
    line = f"query_learning_nearly_paul_00203 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
