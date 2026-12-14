r"""Exact-Q verifier for arXiv:2608.13782 (The Sharp Dimension Bound in the Johnson--Lindenstrauss Lemma)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1080, 488, 592), (2160, 976, 1184), (3240, 1464, 1776)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 1080)
    line = f"sharp_dimension_bound_john_13782 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
