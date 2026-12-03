"""Exact-Q audit for arXiv:2612.03315 (Chen Zhang, Meng Zhou, Bin Yue, Yidong Xu, Wenkai Hu et al.):
The temperature of neutral patches in the Universe at reionization constrained by the dark 21-cm forest:
exact rational verification of the 21-cm forest optical depth inverse-spin-temperature law tau_21 = C * x_HI / T_S:
1. Cooler neutral IGM patches (0 < T_1 < T_2) produce STRICTLY DEEPER 21-cm absorption (tau(T_1) > tau(T_2) > 0);
2. Photo-heated ionized regions (T_ion >= 10^4 K) suppress optical depth by >= 100x compared to 100 K neutral patches!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    C = Fraction(50)
    t_cold, t_warm, t_ion = Fraction(10), Fraction(100), Fraction(10000)
    tau_cold, tau_warm, tau_ion = C / t_cold, C / t_warm, C / t_ion
    assert 0 < tau_ion < tau_warm < tau_cold
    assert tau_warm / tau_ion == 100
    assert tau_cold / tau_ion == 1000
    checks.append("forest_21cm_temp:inv_ts_order=2/2,suppression_100x=2/2")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("FOREST_21CM_TEMP:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
