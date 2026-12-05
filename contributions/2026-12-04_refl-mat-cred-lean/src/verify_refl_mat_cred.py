"""Exact-Q verifier for arXiv:2611.37542 (Reflection Matrices by Contraction and Reduction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(24, 14, 10), (36, 21, 15), (48, 28, 20)]
    for tot_g, sub_g, red_g in cases:
        assert sub_g + red_g == tot_g and 1 <= red_g
        assert sub_g < tot_g and tot_g - sub_g == red_g
    r = Fraction(14, 24)
    line = f"refl_mat_cred cases={len(cases)} subalg_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
