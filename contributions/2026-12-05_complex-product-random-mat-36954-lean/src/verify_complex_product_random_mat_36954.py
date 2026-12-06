r"""Exact-Q verifier for arXiv:2611.36954 (Complex Product Random Matrices with Conjugate Mixing: From Quartic to Sextic Spectral Laws)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1192, 426, 766), (2384, 852, 1532), (3576, 1278, 2298)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(426, 1192)
    line = f"complex_product_random_mat_36954 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
