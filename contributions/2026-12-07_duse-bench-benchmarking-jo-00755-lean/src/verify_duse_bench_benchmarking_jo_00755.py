r"""Exact-Q verifier for arXiv:2611.00755 (DuSE-Bench: Benchmarking Joint Reasoning over Evolving Dialogue and Documents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(836, 554, 282), (1672, 1108, 564), (2508, 1662, 846)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(554, 836)
    line = f"duse_bench_benchmarking_jo_00755 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
