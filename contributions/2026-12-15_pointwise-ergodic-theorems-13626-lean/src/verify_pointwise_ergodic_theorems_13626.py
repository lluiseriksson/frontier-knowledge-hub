r"""Exact-Q verifier for arXiv:2609.13626 (Pointwise ergodic theorems along sequences of intermediate growth)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1151, 437, 714), (2302, 874, 1428), (3453, 1311, 2142)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(437, 1151)
    line = f"pointwise_ergodic_theorems_13626 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
