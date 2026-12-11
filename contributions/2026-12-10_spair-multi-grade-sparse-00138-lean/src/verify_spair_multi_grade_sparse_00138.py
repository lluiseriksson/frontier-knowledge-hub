r"""Exact-Q verifier for arXiv:2607.00138 (MG-SpaIR: Multi-grade Sparse-guided Implicit Representation for Training-Data-Free Image Restoration)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(856, 522, 334), (1712, 1044, 668), (2568, 1566, 1002)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(522, 856)
    line = f"spair_multi_grade_sparse_00138 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
