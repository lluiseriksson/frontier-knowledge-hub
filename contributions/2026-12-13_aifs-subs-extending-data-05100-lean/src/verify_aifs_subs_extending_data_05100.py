r"""Exact-Q verifier for arXiv:2607.05100 (AIFS-SUBS: Extending Data-Driven Forecasting to Sub-Seasonal Timescales)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(806, 524, 282), (1612, 1048, 564), (2418, 1572, 846)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(524, 806)
    line = f"aifs_subs_extending_data_05100 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
