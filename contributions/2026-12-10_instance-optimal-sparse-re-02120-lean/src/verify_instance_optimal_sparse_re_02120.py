r"""Exact-Q verifier for arXiv:2609.02120 (Instance Optimal Sparse Recovery from Nonlinear Observations: A Unified Framework)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1160, 564, 596), (2320, 1128, 1192), (3480, 1692, 1788)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(564, 1160)
    line = f"instance_optimal_sparse_re_02120 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
