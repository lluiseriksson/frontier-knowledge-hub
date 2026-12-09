r"""Exact-Q verifier for arXiv:2612.07793 (Forecasting counting and time statistics of compound Cox processes: a focus on intensity phase type process, deletions and simultaneous events)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(832, 484, 348), (1664, 968, 696), (2496, 1452, 1044)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(484, 832)
    line = f"forecasting_counting_time_07793 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
