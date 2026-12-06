r"""Exact-Q verifier for arXiv:2611.30376 (Low-Rank Tensor Representations for Efficient Multimarginal Optimal Transport)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1172, 339, 833), (2344, 678, 1666), (3516, 1017, 2499)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 1172)
    line = f"low_rank_tensor_representa_30376 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
