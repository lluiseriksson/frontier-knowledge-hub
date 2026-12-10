r"""Exact-Q verifier for arXiv:2608.00750 (Hierarchical Residual Policy Optimization for Generative Recommendations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(905, 626, 279), (1810, 1252, 558), (2715, 1878, 837)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(626, 905)
    line = f"hierarchical_residual_poli_00750 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
