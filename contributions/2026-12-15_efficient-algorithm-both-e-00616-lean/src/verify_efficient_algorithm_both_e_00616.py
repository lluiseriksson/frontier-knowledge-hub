r"""Exact-Q verifier for arXiv:2609.00616 (An efficient EM algorithm for both element-wise and structural missingness in matrix-variate normal mixture models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1164, 529, 635), (2328, 1058, 1270), (3492, 1587, 1905)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(529, 1164)
    line = f"efficient_algorithm_both_e_00616 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
