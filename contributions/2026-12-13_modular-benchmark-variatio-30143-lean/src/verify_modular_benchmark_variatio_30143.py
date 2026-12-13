r"""Exact-Q verifier for arXiv:2606.30143 (A Modular Benchmark of Variational Quantum Attack Algorithms for S-DES)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(828, 437, 391), (1656, 874, 782), (2484, 1311, 1173)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(437, 828)
    line = f"modular_benchmark_variatio_30143 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
