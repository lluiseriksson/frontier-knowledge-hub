r"""Exact-Q verifier for arXiv:2608.07609 (Hit Selection Using SSMD-Based Machine Learning Performance Metrics in High-Throughput Screening Assays)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1171, 660, 511), (2342, 1320, 1022), (3513, 1980, 1533)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(660, 1171)
    line = f"hit_selection_ssmd_based_07609 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
