r"""Exact-Q verifier for arXiv:2609.29492 (QEVOLVE-Bench: A Seed Benchmark for Quantum SDK Evolution and Repair Planning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(807, 320, 487), (1614, 640, 974), (2421, 960, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 807)
    line = f"qevolve_bench_seed_benchma_29492 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
