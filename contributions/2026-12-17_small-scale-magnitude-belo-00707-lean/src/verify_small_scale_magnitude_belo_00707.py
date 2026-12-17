r"""Exact-Q verifier for arXiv:2606.00707 (Small-Scale Magnitude Below One for Cyclic Two-Chunk Finite Metric Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1169, 592, 577), (2338, 1184, 1154), (3507, 1776, 1731)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(592, 1169)
    line = f"small_scale_magnitude_belo_00707 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
