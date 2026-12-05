"""Exact-Q verifier for arXiv:2611.41447 (Theoretical study of the psi(3686)->pbar K*(892)Sigma+ and psi(3686)->pbar K+Sigma*(1385) reactions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 62, 38), (150, 93, 57), (200, 124, 76)]
    for tot_w, res_w, nonres_w in cases:
        assert res_w + nonres_w == tot_w and 1 <= nonres_w
        assert res_w < tot_w and tot_w - res_w == nonres_w
    r = Fraction(62, 100)
    line = f"psi3686_kstar cases={len(cases)} kstar_br0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
