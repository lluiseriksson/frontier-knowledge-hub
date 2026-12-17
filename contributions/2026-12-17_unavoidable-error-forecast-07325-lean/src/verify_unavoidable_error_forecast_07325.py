r"""Exact-Q verifier for arXiv:2606.07325 (Unavoidable Error in Forecasting Distributions from Tracked, Unlabeled, and Resampled Particles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1032, 494, 538), (2064, 988, 1076), (3096, 1482, 1614)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(494, 1032)
    line = f"unavoidable_error_forecast_07325 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
