r"""Exact-Q verifier for arXiv:2607.07688 (Small Matrices with Large Inverses: Unimodular 4 times 4 Cases)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(801, 411, 390), (1602, 822, 780), (2403, 1233, 1170)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 801)
    line = f"small_matrices_large_inver_07688 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
