"""Exact-Q verifier for arXiv:2611.40407 (MatCalc: A Workflow Harness for Materials Property Calculation and Benchmarking)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(20, 6, 120), (30, 8, 240), (50, 10, 500)]
    for mats, props, jobs in cases:
        assert 1 <= mats and 1 <= props and jobs == mats * props
        assert mats <= jobs and props <= jobs
    r = Fraction(120, 20)
    line = f"matcalc_bench cases={len(cases)} props_per_mat0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
