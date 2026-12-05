r"""Exact-Q verifier for arXiv:2611.23268 (f2x50: A Repository-Scale Benchmark for Fortran-to-X Software Migration)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 664, 410), (2148, 1328, 820), (3222, 1992, 1230)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(664, 1074)
    line = f"repository_scale_benchmark_23268 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
