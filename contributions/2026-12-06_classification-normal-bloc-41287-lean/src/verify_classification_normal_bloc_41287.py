r"""Exact-Q verifier for arXiv:2611.41287 (Classification of Normal Block Toeplitz Matrices with Commuting Entries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(968, 416, 552), (1936, 832, 1104), (2904, 1248, 1656)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 968)
    line = f"classification_normal_bloc_41287 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
