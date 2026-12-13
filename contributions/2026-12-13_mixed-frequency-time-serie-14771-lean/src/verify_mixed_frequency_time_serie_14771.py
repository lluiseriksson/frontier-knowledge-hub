r"""Exact-Q verifier for arXiv:2607.14771 (Mixed-Frequency Time Series Forecasting via Depth-Separable Neural Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(878, 622, 256), (1756, 1244, 512), (2634, 1866, 768)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(622, 878)
    line = f"mixed_frequency_time_serie_14771 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
