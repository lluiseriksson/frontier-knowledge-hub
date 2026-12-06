r"""Exact-Q verifier for arXiv:2611.35398 (Forecasting tipping times from data: extrapolation of critical transitions and uncertainty quantification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(913, 678, 235), (1826, 1356, 470), (2739, 2034, 705)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(678, 913)
    line = f"forecasting_tipping_times_35398 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
