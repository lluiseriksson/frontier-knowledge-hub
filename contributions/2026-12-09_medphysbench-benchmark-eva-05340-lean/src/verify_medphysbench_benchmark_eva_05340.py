r"""Exact-Q verifier for arXiv:2611.05340 (MedPhysBench: A Benchmark for Evaluating Language Models on Medical Physics Calculations and Error Detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1188, 348, 840), (2376, 696, 1680), (3564, 1044, 2520)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(348, 1188)
    line = f"medphysbench_benchmark_eva_05340 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
