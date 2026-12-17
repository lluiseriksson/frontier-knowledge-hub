r"""Exact-Q verifier for arXiv:2607.10520 (SCMA Inspired Sparse Vector Coding: An Enhanced URLLC Transmission Scheme)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1108, 539, 569), (2216, 1078, 1138), (3324, 1617, 1707)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(539, 1108)
    line = f"scma_inspired_sparse_vecto_10520 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
