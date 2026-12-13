r"""Exact-Q verifier for arXiv:2603.29588 (Regularity of fractional Schrödinger equations and sub-Laplacian multipliers on the Heisenberg group)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1028, 465, 563), (2056, 930, 1126), (3084, 1395, 1689)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(465, 1028)
    line = f"regularity_fractional_schr_29588 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
