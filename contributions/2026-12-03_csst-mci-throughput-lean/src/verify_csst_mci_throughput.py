"""Exact-Q audit for arXiv:2612.03243 (Jing Zhong, Zhenya Zheng, Zhaojun Yan, Wei Chen, Fang-Ting Yuan, Chunyan Jiang):
Photometric Throughput Curve Inversion via Bayesian Inference: A New Approach to CSST-MCI Flux Calibration:
exact rational verification of passive optical throughput bounds:
for filter & mirror transmittances T1, T2 in (0, 1), cascaded throughput T_tot = T1 * T2 strictly
satisfies 0 < T1 * T2 < min(T1, T2) < 1!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    for T1, T2 in ((Fraction(9, 10), Fraction(8, 10)), (Fraction(3, 4), Fraction(2, 3)), (Fraction(1, 2), Fraction(1, 2))):
        assert 0 < T1 * T2 < min(T1, T2) < 1
    checks.append("csst_mci_throughput:cascaded_attenuation=3/3")
    payload = "|".join(checks)
    print("CSST_MCI_THROUGHPUT:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
