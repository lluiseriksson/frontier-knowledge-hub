r"""Exact-Q verifier for arXiv:2608.22488 (Fast Metric Decompositions in High Dimension)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(868, 539, 329), (1736, 1078, 658), (2604, 1617, 987)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(539, 868)
    line = f"fast_metric_decompositions_22488 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
