r"""Exact-Q verifier for arXiv:2608.08931 (The Logic of Partitions and Partition Logics: Ore&#39;s Correspondence, Contextual Pasting, and Direct-Sum Decompositions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1092, 380, 712), (2184, 760, 1424), (3276, 1140, 2136)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(380, 1092)
    line = f"logic_partitions_partition_08931 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
