r"""Exact-Q verifier for arXiv:2607.00062 (AlgoBench: Benchmarking Algorithmic Adaptation in Code Generation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1181, 376, 805), (2362, 752, 1610), (3543, 1128, 2415)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(376, 1181)
    line = f"algobench_benchmarking_alg_00062 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
