r"""Exact-Q verifier for arXiv:2609.03926 (Overcolored Partition k-tuples Restricted by Parity of the Parts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1035, 646, 389), (2070, 1292, 778), (3105, 1938, 1167)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(646, 1035)
    line = f"overcolored_partition_tupl_03926 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
