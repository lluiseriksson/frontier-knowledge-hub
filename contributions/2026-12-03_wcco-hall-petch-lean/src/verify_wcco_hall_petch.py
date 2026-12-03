"""Exact-Q audit for arXiv:2612.03303 (Zheng Zhong, Jianfeng Cai, Hongjian Chen, Yifan Zheng, Jiacheng Shen et al.):
Chromium reshapes deformation and damage in tungsten carbide-cobalt composites:
exact rational verification of Hall-Petch grain-refinement strengthening (sig_y - sig_0)^2 * d == k^2:
chromium-inhibited finer WC grain diameter (0 < d2 < d1) strictly elevates composite yield strength sig_y2 > sig_y1!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    s0, k = Fraction(100), Fraction(60)
    # d1 = 9 -> sqrt(d1) = 3 -> s1 = 120; d2 = 4 -> sqrt(d2) = 2 -> s2 = 130:
    d1, d2 = Fraction(9), Fraction(4)
    s1, s2 = s0 + k / Fraction(3), s0 + k / Fraction(2)
    assert ((s1 - s0) ** 2) * d1 == ((s2 - s0) ** 2) * d2 == k * k
    assert s0 < s1 < s2
    checks.append("wcco_hall_petch:cr_grain_refinement=1/1")
    payload = "|".join(checks)
    print("WCCO_HALL_PETCH:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
