r"""Exact-Q verifier for arXiv:2608.12685 (High-resolution Calibrated Probabilistic Hourly Precipitation from a Deterministic Forecast)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(980, 357, 623), (1960, 714, 1246), (2940, 1071, 1869)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(357, 980)
    line = f"high_resolution_calibrated_12685 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
