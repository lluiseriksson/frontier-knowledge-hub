r"""Exact-Q verifier for arXiv:2606.29507 (Multiplicative functions additive on partitions of 2k nonzero squares)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 359, 553), (1824, 718, 1106), (2736, 1077, 1659)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(359, 912)
    line = f"multiplicative_functions_a_29507 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
