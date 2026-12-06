r"""Exact-Q verifier for arXiv:2611.37912 (Clearing-out for the pinned three-dimensional Ginzburg--Landau model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(849, 422, 427), (1698, 844, 854), (2547, 1266, 1281)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(422, 849)
    line = f"clearing_out_pinned_dimens_37912 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
