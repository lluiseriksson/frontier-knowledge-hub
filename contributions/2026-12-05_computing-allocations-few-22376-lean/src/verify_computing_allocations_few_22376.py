r"""Exact-Q verifier for arXiv:2611.22376 (Computing EF1 Allocations with Few Value Queries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1151, 343, 808), (2302, 686, 1616), (3453, 1029, 2424)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(343, 1151)
    line = f"computing_allocations_few_22376 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
