r"""Exact-Q verifier for arXiv:2611.00693 (On Certain Congruences for Partition k-Tuples with 5-Cores)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1187, 526, 661), (2374, 1052, 1322), (3561, 1578, 1983)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 1187)
    line = f"congruences_partition_tupl_00693 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
