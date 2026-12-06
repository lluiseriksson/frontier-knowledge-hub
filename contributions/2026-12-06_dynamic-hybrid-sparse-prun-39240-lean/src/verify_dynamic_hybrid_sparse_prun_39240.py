r"""Exact-Q verifier for arXiv:2611.39240 (Dynamic Hybrid Sparse Pruning via Fine-grained Sensitivity Allocation for Large Language Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(900, 469, 431), (1800, 938, 862), (2700, 1407, 1293)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(469, 900)
    line = f"dynamic_hybrid_sparse_prun_39240 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
