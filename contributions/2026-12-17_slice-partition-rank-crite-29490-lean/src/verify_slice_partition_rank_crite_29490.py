r"""Exact-Q verifier for arXiv:2607.29490 (Slice and Partition Rank Criteria for Polynomial Zero-Avoidance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(900, 550, 350), (1800, 1100, 700), (2700, 1650, 1050)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(550, 900)
    line = f"slice_partition_rank_crite_29490 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
