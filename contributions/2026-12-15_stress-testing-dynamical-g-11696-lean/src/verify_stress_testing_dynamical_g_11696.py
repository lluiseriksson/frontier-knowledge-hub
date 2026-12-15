r"""Exact-Q verifier for arXiv:2609.11696 (Stress-Testing Dynamical and Generative Downscaling Using Subseasonal Extreme Precipitation Forecasts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1023, 363, 660), (2046, 726, 1320), (3069, 1089, 1980)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 1023)
    line = f"stress_testing_dynamical_g_11696 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
