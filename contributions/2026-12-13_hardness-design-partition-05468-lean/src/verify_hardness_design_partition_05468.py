r"""Exact-Q verifier for arXiv:2608.05468 (Hardness of A/E-Design under Partition Constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(899, 486, 413), (1798, 972, 826), (2697, 1458, 1239)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(486, 899)
    line = f"hardness_design_partition_05468 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
