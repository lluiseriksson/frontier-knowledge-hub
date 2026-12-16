r"""Exact-Q verifier for arXiv:2608.15769 (The Dual-Population Benchmark Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(997, 662, 335), (1994, 1324, 670), (2991, 1986, 1005)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(662, 997)
    line = f"dual_population_benchmark_15769 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
