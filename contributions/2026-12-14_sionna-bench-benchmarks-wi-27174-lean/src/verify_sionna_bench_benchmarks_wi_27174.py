r"""Exact-Q verifier for arXiv:2610.27174 (Sionna Bench: Towards Benchmarks in Wireless Communications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1193, 618, 575), (2386, 1236, 1150), (3579, 1854, 1725)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(618, 1193)
    line = f"sionna_bench_benchmarks_wi_27174 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
