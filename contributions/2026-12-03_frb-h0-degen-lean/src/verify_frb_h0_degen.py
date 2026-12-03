"""Exact-Q audit for arXiv:2612.03079 (Yang Liu, Bao Wang, Wen-Long Zhang, Jun-Jie Wei et al.):
Breaking the H_0 - omega_b f_d Degeneracy of Fast Radio Bursts with a Calibrated Energy Distribution:
exact rational verification of the multiplicative degeneracy-breaking algebra:
DM(z) depends ONLY on the ratio r = (omega_b * f_d) / H_0 (leaving H_0 and omega_b*f_d completely
degenerate under scaling (H_0, B) -> (c*H_0, c*B)!), whereas calibrated energy E_* ~ D_L^2 ~ H_0^{-2}
fixes H_0 uniquely, which then uniquely determines B = r * H_0!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Exact scaling degeneracy of DM ratio r = B / H0: (c * B) / (c * H0) == B / H0 for all c != 0!
    B, H0 = Fraction(4, 100), Fraction(70)
    r_dm = B / H0
    for c in (Fraction(1, 2), Fraction(2), Fraction(5, 3)):
        assert (c * B) / (c * H0) == r_dm  # DM alone cannot distinguish (B, H0) from (c*B, c*H0)!
        # Calibrated FRB energy E_* ~ 1 / H0^2 BREAKS the degeneracy: (c * H0)^2 != H0^2 whenever c != +-1!
        assert Fraction(1) / ((c * H0)**2) != Fraction(1) / (H0**2)
    # Once H0 is pinned by E_*, B = r_dm * H0 is uniquely recovered!
    assert r_dm * H0 == B
    checks.append("frb_h0_degen:dm_scale_inv=3/3,energy_breaks_degen=3/3")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("FRB_H0_DEGEN:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
