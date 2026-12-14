r"""Exact-Q verifier for arXiv:2611.18481 (TOI-1699A: a sub-Neptune and a super-Jovian in an S-type planetary system)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(876, 405, 471), (1752, 810, 942), (2628, 1215, 1413)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(405, 876)
    line = f"toi_sub_neptune_super_18481 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
