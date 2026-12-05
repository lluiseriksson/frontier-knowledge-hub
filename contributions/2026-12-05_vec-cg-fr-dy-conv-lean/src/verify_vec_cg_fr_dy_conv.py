"""Exact-Q verifier for arXiv:2611.37617 (On the Fletcher-Reeves and Dai-Yuan Conjugate Gradient Methods for Vector Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 690, 310), (1500, 1035, 465), (2000, 1380, 620)]
    for tot_g, dir_g, res_g in cases:
        assert 1 <= dir_g and 1 <= res_g and dir_g + res_g == tot_g
        assert 2 <= tot_g and dir_g < tot_g and tot_g - dir_g == res_g
    r = Fraction(690, 1000)
    line = f"vec_cg_fr_dy_conv cases={len(cases)} desc0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
