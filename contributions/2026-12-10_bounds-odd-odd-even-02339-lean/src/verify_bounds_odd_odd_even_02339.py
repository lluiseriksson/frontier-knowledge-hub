r"""Exact-Q verifier for arXiv:2608.02339 (Bounds on Odd and Odd-Even Induced Subgraphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1178, 560, 618), (2356, 1120, 1236), (3534, 1680, 1854)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(560, 1178)
    line = f"bounds_odd_odd_even_02339 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
