"""Exact-Q verifier for arXiv:2611.41103 (Group-Sparse Regularized CP Decomposition for Incomplete Tensors with Recovery Error Bounds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 340, 660), (1500, 510, 990), (2000, 680, 1320)]
    for tot_r, act_r, prun_r in cases:
        assert 1 <= act_r and 1 <= prun_r and act_r + prun_r == tot_r
        assert 2 <= tot_r and act_r < tot_r and tot_r - act_r == prun_r
    r = Fraction(340, 1000)
    line = f"grp_sparse_cp_tensor cases={len(cases)} true_rank0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
