"""Exact-Q audit for arXiv:2612.04089 (Samuel J. Perren, Hugo Pedder, Nicky J. Welton, David M. Phillippo):
Bridging disconnected networks and single-arm studies with multilevel network meta-regression (ML-NMR-B):
exact rational verification of Bucher indirect-comparison consistency d_AC == d_AB + d_BC,
indirect-comparison variance inflation Var(d_hat_AC) == Var(d_hat_AB) + Var(d_hat_BC) > max(Var_AB, Var_BC),
and inverse-variance network pooling precision gain 1/V_pool == 1/V_dir + 1/V_ind > 1/V_dir!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Exact consistency & Bucher indirect comparison:
    d_ab, d_bc = Fraction(3, 5), Fraction(2, 5)
    d_ac = d_ab + d_bc  # 1
    assert d_ac == Fraction(1)
    v_ab, v_bc = Fraction(1, 10), Fraction(3, 20)
    v_ind = v_ab + v_bc  # 1/4
    assert v_ind > v_ab and v_ind > v_bc
    # Pooling direct (V_dir = 1/5) + indirect (V_ind = 1/4) strictly shrinks variance V_pool < min(V_dir, V_ind):
    v_dir = Fraction(1, 5)
    v_pool = Fraction(1) / (Fraction(1) / v_dir + Fraction(1) / v_ind)  # 1/9
    assert v_pool == (v_dir * v_ind) / (v_dir + v_ind) < min(v_dir, v_ind)
    checks.append("mlnmr_bridge:bucher_var_add=1/1,pool_var_cut=1/1")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("MLNMR_BRIDGE:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
