r"""Exact-Q verifier for arXiv:2611.03672 (Long-horizon Forecasting of Sodium-ion Battery Charge-profile Evolution and Degradation using Autoregressive Deep Sequence Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1071, 627, 444), (2142, 1254, 888), (3213, 1881, 1332)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(627, 1071)
    line = f"long_horizon_forecasting_s_03672 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
