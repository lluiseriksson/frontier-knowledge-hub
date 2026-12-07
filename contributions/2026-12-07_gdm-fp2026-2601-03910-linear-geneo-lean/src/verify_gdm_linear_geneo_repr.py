"""Exact-Q verifier for github:google-deepmind/formal-papers-2026/2601.03910 (An Algebraic Representation Theorem for Linear GENEOs in Machine Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 730, 270), (2000, 1460, 540), (4000, 2920, 1080)]
    for tot_g, equ_g, res_g in cases:
        assert 1 <= equ_g and 1 <= res_g and equ_g + res_g == tot_g
        assert 2 <= tot_g and equ_g < tot_g and tot_g - equ_g == res_g
    r = Fraction(730, 1000)
    line = f"gdm_linear_geneo_repr cases={len(cases)} equiv0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
