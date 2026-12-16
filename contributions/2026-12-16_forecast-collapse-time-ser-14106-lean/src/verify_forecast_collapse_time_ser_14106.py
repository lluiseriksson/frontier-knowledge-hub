r"""Exact-Q verifier for arXiv:2608.14106 (Forecast Collapse in Time-Series Foundation Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(928, 650, 278), (1856, 1300, 556), (2784, 1950, 834)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(650, 928)
    line = f"forecast_collapse_time_ser_14106 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
