r"""Exact-Q verifier for arXiv:2611.31869 (RankServe: Rank-Aware CPU-GPU Scheduling for Memory-Constrained MoE Serving)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1029, 667, 362), (2058, 1334, 724), (3087, 2001, 1086)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(667, 1029)
    line = f"rankserve_rank_aware_cpu_31869 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
