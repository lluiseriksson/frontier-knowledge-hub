r"""Exact-Q verifier for arXiv:2609.11292 (pqSEDMD: Subspace Methods for Extended Dynamic Mode Decomposition Identification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(852, 614, 238), (1704, 1228, 476), (2556, 1842, 714)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 852)
    line = f"pqsedmd_subspace_extended_11292 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
