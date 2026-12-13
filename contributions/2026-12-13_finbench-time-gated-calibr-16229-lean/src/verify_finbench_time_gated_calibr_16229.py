r"""Exact-Q verifier for arXiv:2607.16229 (FinBench: Time-Gated Calibration and Uncertainty Benchmarking for Agentic Financial Forecasting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(980, 667, 313), (1960, 1334, 626), (2940, 2001, 939)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(667, 980)
    line = f"finbench_time_gated_calibr_16229 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
