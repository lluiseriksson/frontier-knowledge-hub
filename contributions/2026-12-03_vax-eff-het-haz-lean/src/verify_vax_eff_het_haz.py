"""Exact-Q audit for arXiv:2612.02805 (Zhuoya He, Robert Trangucci, Sarah Emerson):
Modeling Time-Varying Vaccine Efficacy under Heterogeneous Baseline Hazards:
exact rational verification of multiplicative site-baseline invariance of proportional vaccine efficacy
VE = 1 - h_vax / h_plc = 1 - r: scaling site s baseline hazard by any c_s > 0 preserves VE identically,
while naively pooling heterogeneous sites with imbalanced vaccination fractions creates exact Simpson's
bias (apparent pooled VE can be strictly smaller than true constant site-level VE!)."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # True constant hazard ratio r = 1/4 -> true VE = 3/4 at EVERY site regardless of baseline hazard c_s:
    r = Fraction(1, 4)
    ve_true = 1 - r  # 3/4
    for c_s in (Fraction(1, 100), Fraction(1, 20), Fraction(1, 5), Fraction(1, 2)):
        assert 1 - (c_s * r) / c_s == ve_true
    # Exact Simpson's pooling bias across 2 sites with heterogeneous baseline hazards (c1=1/100, c2=1/5):
    # Site 1 (low risk): 100 vax, 400 plc; Site 2 (high risk): 400 vax, 100 plc:
    c1, c2 = Fraction(1, 100), Fraction(1, 5)
    ev_vax = 100 * c1 * r + 400 * c2 * r   # 1/4 + 20 = 81/4
    ev_plc = 400 * c1 + 100 * c2           # 4 + 20 = 24
    # Equal total person-time (500 each), yet naive pooled VE = 1 - (81/4)/24 = 1 - 27/32 = 5/32 << 3/4!!
    ve_pooled = 1 - ev_vax / ev_plc
    assert ve_pooled == Fraction(5, 32) < ve_true
    checks.append("vax_eff_het_haz:site_inv=4/4,simpson_bias_5_32_lt_3_4=1/1")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("VAX_EFF_HET_HAZ:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
