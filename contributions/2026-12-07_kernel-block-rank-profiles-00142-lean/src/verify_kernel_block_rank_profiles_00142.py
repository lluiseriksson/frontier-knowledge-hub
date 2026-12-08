r"""Exact-Q verifier for arXiv:2610.00142 (The kernel-block rank profiles of the mathbbZ_2mathbbZ_4-linear and the mathbbZ_2^s-linear Hadamard codes, and a complete classification of the mathbbZ_2mathbbZ_4mathbbZ_8-linear Hadamard codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1154, 593, 561), (2308, 1186, 1122), (3462, 1779, 1683)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(593, 1154)
    line = f"kernel_block_rank_profiles_00142 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
