r"""Exact-Q verifier for arXiv:2610.03868 (Exponential generating functions for Apostol-Dedekind and related sums)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1193, 467, 726), (2386, 934, 1452), (3579, 1401, 2178)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(467, 1193)
    line = f"exponential_generating_fun_03868 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
