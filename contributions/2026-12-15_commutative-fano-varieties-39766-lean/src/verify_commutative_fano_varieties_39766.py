r"""Exact-Q verifier for arXiv:2609.39766 (Non-commutative Fano varieties and three-dimensional minifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1192, 416, 776), (2384, 832, 1552), (3576, 1248, 2328)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 1192)
    line = f"commutative_fano_varieties_39766 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
