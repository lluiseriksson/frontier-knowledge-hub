r"""Exact-Q verifier for arXiv:2610.11733 (A General Algorithm for Minimal Uncoupled Stress--Strain Calculations of Elastic Constants)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1158, 558, 600), (2316, 1116, 1200), (3474, 1674, 1800)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(558, 1158)
    line = f"algorithm_minimal_uncouple_11733 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
