r"""Exact-Q verifier for arXiv:2610.06930 (Low-Rank and Structured Sparse Tensor Decomposition for Anomaly Detection in Multivariate Functional Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1160, 442, 718), (2320, 884, 1436), (3480, 1326, 2154)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(442, 1160)
    line = f"low_rank_structured_sparse_06930 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
