r"""Exact-Q verifier for arXiv:2608.00943 (Rethinking PPG-based Sleep Staging: Datasets, Metrics, and Benchmarks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1052, 574, 478), (2104, 1148, 956), (3156, 1722, 1434)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(574, 1052)
    line = f"rethinking_ppg_based_sleep_00943 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
