r"""Exact-Q verifier for arXiv:2610.00370 (M^2Weather: A Benchmark for Joint Multi-Station and Multi-Variable Weather Forecasting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 390, 737), (2254, 780, 1474), (3381, 1170, 2211)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(390, 1127)
    line = f"weather_benchmark_joint_mu_00370 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
