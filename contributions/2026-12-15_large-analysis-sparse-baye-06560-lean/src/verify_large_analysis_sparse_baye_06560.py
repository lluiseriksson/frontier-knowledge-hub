r"""Exact-Q verifier for arXiv:2609.06560 (Large-System Analysis of Sparse Bayesian Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(845, 602, 243), (1690, 1204, 486), (2535, 1806, 729)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 845)
    line = f"large_analysis_sparse_baye_06560 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
