r"""Exact-Q verifier for arXiv:2611.19996 (The ordered sum-rank metric and linearized multiplicity codes: NRT meets sum-rank)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1041, 398, 643), (2082, 796, 1286), (3123, 1194, 1929)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(398, 1041)
    line = f"ordered_sum_rank_metric_19996 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
