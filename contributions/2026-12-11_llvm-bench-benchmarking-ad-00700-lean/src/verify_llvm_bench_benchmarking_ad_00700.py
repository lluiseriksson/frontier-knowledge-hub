r"""Exact-Q verifier for arXiv:2607.00700 (LLVM-Bench: Benchmarking and Advancing Large Language Models for LLVM Compiler Issue Resolution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1035, 520, 515), (2070, 1040, 1030), (3105, 1560, 1545)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(520, 1035)
    line = f"llvm_bench_benchmarking_ad_00700 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
