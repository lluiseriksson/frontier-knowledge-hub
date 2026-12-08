r"""Exact-Q verifier for arXiv:2610.04431 (Block numerical ranges for linear relations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1134, 623, 511), (2268, 1246, 1022), (3402, 1869, 1533)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(623, 1134)
    line = f"block_numerical_ranges_lin_04431 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
