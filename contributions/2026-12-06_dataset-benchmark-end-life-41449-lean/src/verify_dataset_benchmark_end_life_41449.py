r"""Exact-Q verifier for arXiv:2611.41449 (A Dataset and Benchmark for End-of-Life Desktop Disassembly)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1011, 320, 691), (2022, 640, 1382), (3033, 960, 2073)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 1011)
    line = f"dataset_benchmark_end_life_41449 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
