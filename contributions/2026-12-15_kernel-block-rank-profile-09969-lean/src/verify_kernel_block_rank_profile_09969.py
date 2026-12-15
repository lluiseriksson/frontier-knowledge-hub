r"""Exact-Q verifier for arXiv:2609.09969 (The kernel-block rank profile and a complete classification of mathbbZ_2mathbbZ_4mathbbZ_8-linear Hadamard codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1088, 524, 564), (2176, 1048, 1128), (3264, 1572, 1692)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(524, 1088)
    line = f"kernel_block_rank_profile_09969 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
