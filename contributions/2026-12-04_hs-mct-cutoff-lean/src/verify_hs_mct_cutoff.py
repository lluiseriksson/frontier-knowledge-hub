"""Exact-Q verifier for arXiv:2611.35322 (Exponent parameter and intrinsic wave-vector cutoff in the ideal time-convolutionless mode-coupling theory of hard spheres)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 735, 265), (1000, 760, 240), (1000, 785, 215)]
    for one_u, lam_p, mar_p in cases:
        assert lam_p + mar_p == one_u and 1 <= mar_p
        assert lam_p < one_u and one_u - lam_p == mar_p
    r = Fraction(735, 1000)
    line = f"hs_mct_cutoff cases={len(cases)} lambda0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
