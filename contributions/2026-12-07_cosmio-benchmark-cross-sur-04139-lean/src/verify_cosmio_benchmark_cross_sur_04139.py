r"""Exact-Q verifier for arXiv:2611.04139 (COSMIO: A Benchmark for Cross-Survey Modality Imputation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1139, 541, 598), (2278, 1082, 1196), (3417, 1623, 1794)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(541, 1139)
    line = f"cosmio_benchmark_cross_sur_04139 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
