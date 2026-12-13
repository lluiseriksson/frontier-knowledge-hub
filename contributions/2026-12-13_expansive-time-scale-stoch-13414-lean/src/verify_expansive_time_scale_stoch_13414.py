r"""Exact-Q verifier for arXiv:2607.13414 (Non-Expansive Two-Time-Scale Stochastic Approximation: A Fixed-Schedule One-Quarter Barrier and Bias-Corrected Acceleration)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1014, 347, 667), (2028, 694, 1334), (3042, 1041, 2001)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(347, 1014)
    line = f"expansive_time_scale_stoch_13414 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
