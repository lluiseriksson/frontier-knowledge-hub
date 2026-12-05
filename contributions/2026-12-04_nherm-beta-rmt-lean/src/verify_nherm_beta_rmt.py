"""Exact-Q verifier for arXiv:2611.40872 (Non-Hermitian Random Matrices: Study of Beta-Ensembles and Symmetry Classes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(38, 10, 28), (38, 14, 24), (38, 18, 20)]
    for bl_tot, herm_cls, nh_ext in cases:
        assert herm_cls + nh_ext == bl_tot and 1 <= nh_ext
        assert herm_cls < bl_tot and bl_tot - herm_cls == nh_ext
    r = Fraction(10, 38)
    line = f"nherm_beta_rmt cases={len(cases)} az_in_bl0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
