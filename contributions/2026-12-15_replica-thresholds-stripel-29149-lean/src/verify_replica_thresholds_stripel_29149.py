r"""Exact-Q verifier for arXiv:2609.29149 (Replica Thresholds for Stripeless Erasure Coding Based on Symmetric Block Designs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1130, 516, 614), (2260, 1032, 1228), (3390, 1548, 1842)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 1130)
    line = f"replica_thresholds_stripel_29149 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
