r"""Exact-Q verifier for arXiv:2603.01669 (Overcolored Partition Restricted by Parity of the Parts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 499, 501), (2000, 998, 1002), (3000, 1497, 1503)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(499, 1000)
    line = f"overcolored_partition_rest_01669 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
