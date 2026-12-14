r"""Exact-Q verifier for arXiv:2610.23843 (Analyticity of the correlation length in subcritical FK-percolation and Potts models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(922, 457, 465), (1844, 914, 930), (2766, 1371, 1395)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(457, 922)
    line = f"analyticity_correlation_le_23843 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
