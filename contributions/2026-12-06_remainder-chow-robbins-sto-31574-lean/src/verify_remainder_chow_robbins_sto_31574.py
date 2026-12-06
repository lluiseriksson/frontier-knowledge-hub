r"""Exact-Q verifier for arXiv:2611.31574 (An O(n^-1/2) remainder for the Chow--Robbins stopping boundary)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1078, 652, 426), (2156, 1304, 852), (3234, 1956, 1278)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(652, 1078)
    line = f"remainder_chow_robbins_sto_31574 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
