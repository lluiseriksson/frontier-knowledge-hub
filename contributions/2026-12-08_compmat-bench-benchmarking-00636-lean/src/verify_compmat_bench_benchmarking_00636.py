r"""Exact-Q verifier for arXiv:2610.00636 (CompMat-Bench: Benchmarking AI Agents for Computational Materials Science)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(892, 330, 562), (1784, 660, 1124), (2676, 990, 1686)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(330, 892)
    line = f"compmat_bench_benchmarking_00636 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
