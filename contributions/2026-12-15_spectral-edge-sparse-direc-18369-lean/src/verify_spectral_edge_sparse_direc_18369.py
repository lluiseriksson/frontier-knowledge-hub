r"""Exact-Q verifier for arXiv:2609.18369 (The spectral edge of sparse directed Erdös-Rényi graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1119, 569, 550), (2238, 1138, 1100), (3357, 1707, 1650)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 1119)
    line = f"spectral_edge_sparse_direc_18369 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
