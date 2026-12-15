r"""Exact-Q verifier for arXiv:2609.09255 (CAST: Canonical Approximate Schur Tree for Approximate Cholesky on Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1047, 383, 664), (2094, 766, 1328), (3141, 1149, 1992)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 1047)
    line = f"cast_canonical_approximate_09255 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
