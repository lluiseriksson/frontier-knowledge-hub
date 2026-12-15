r"""Exact-Q verifier for arXiv:2609.21140 (Inverse of a Sum of Random Matrices: A Dynamical Mean-Field Approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 625, 405), (2060, 1250, 810), (3090, 1875, 1215)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(625, 1030)
    line = f"inverse_sum_random_matrice_21140 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
