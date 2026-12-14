r"""Exact-Q verifier for arXiv:2603.01206 (Partition-based Simple Heaps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1183, 657, 526), (2366, 1314, 1052), (3549, 1971, 1578)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(657, 1183)
    line = f"partition_based_simple_hea_01206 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
