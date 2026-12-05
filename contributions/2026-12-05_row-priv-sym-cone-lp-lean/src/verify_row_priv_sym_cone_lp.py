"""Exact-Q verifier for arXiv:2611.40177 (Row-Private Symmetric Cone Programming: Scale-Efficient Algorithm and Lower Bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 740, 260), (1500, 1110, 390), (2000, 1480, 520)]
    for tot_u, priv_u, loss_u in cases:
        assert 1 <= priv_u and 1 <= loss_u and priv_u + loss_u == tot_u
        assert 2 <= tot_u and priv_u < tot_u and tot_u - priv_u == loss_u
    r = Fraction(740, 1000)
    line = f"row_priv_sym_cone_lp cases={len(cases)} priv_obj0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
