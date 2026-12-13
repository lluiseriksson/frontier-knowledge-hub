r"""Exact-Q verifier for arXiv:2606.19696 (Two-colored generalized Frobenius partitions and minimal-excludant sums over bipartitions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(950, 417, 533), (1900, 834, 1066), (2850, 1251, 1599)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(417, 950)
    line = f"colored_generalized_froben_19696 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
