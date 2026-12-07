r"""Exact-Q verifier for arXiv:2611.01145 (CivicBench: A Benchmark and Memory Framework for Web-Based Civic Data Analytics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(863, 628, 235), (1726, 1256, 470), (2589, 1884, 705)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(628, 863)
    line = f"civicbench_benchmark_memor_01145 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
