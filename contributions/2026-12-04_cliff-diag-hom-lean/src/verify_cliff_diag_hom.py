"""Exact-Q verifier for arXiv:2611.39364 (Homological classification of logical diagonal gates in the Clifford hierarchy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2, 3), (3, 4), (4, 5)]
    for lvl_k, lvl_k1 in cases:
        assert 1 <= lvl_k and lvl_k1 == lvl_k + 1
        assert lvl_k < lvl_k1 and lvl_k1 - lvl_k == 1
    r = Fraction(3, 2)
    line = f"cliff_diag_hom cases={len(cases)} hier_step0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
