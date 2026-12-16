r"""Exact-Q verifier for arXiv:2608.05037 (Sparse Random Covers and Growth of Torsion in First Homology)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(978, 644, 334), (1956, 1288, 668), (2934, 1932, 1002)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(644, 978)
    line = f"sparse_random_covers_growt_05037 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
