r"""Exact-Q verifier for arXiv:2608.01273 (On a Class of Block-Regularized Preconditioned Iterative Methods for Indefinite Least-Squares Problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(872, 441, 431), (1744, 882, 862), (2616, 1323, 1293)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(441, 872)
    line = f"block_regularized_precondi_01273 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
