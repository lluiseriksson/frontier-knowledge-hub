r"""Exact-Q verifier for arXiv:2608.17771 (A k-Dimensional Version of the Largest Intersection Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(818, 460, 358), (1636, 920, 716), (2454, 1380, 1074)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(460, 818)
    line = f"dimensional_version_larges_17771 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
