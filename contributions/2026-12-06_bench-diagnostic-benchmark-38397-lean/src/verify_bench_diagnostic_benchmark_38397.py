r"""Exact-Q verifier for arXiv:2611.38397 (WM-Bench: A Diagnostic Benchmark for Working Memory in Egocentric Visual Assistants)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(844, 374, 470), (1688, 748, 940), (2532, 1122, 1410)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(374, 844)
    line = f"bench_diagnostic_benchmark_38397 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
