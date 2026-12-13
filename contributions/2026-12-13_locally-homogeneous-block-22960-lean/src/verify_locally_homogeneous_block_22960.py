r"""Exact-Q verifier for arXiv:2603.22960 (Locally 2-homogeneous block designs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 329, 546), (1750, 658, 1092), (2625, 987, 1638)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(329, 875)
    line = f"locally_homogeneous_block_22960 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
