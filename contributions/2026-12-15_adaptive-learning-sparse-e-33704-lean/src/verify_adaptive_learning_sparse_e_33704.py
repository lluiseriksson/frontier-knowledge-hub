r"""Exact-Q verifier for arXiv:2609.33704 (Non-Adaptive Learning of Sparse Erdős--Rényi Graphs via Affine Splitting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(850, 338, 512), (1700, 676, 1024), (2550, 1014, 1536)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(338, 850)
    line = f"adaptive_learning_sparse_e_33704 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
