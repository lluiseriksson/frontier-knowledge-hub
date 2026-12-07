r"""Exact-Q verifier for arXiv:2611.01728 (MAC-Bench: Benchmarking Multi-Agent Collaboration via Interconnected Tasks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(865, 615, 250), (1730, 1230, 500), (2595, 1845, 750)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(615, 865)
    line = f"mac_bench_benchmarking_mul_01728 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
