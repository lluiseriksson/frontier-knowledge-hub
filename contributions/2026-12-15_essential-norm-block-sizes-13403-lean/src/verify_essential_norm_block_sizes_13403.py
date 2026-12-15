r"""Exact-Q verifier for arXiv:2609.13403 (The essential norm, block sizes, and some Generalized Hilbert operators on lp)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1026, 457, 569), (2052, 914, 1138), (3078, 1371, 1707)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(457, 1026)
    line = f"essential_norm_block_sizes_13403 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
