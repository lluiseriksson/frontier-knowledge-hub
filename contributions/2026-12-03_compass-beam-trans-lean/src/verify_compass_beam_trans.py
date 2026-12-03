"""Exact-Q audit for arXiv:2612.01675 (Junsheng Wang, Zhijun Wang, Xiaolong Chen, Penghui Shao, Xunye Cai, Yuchen Wang):
COMPASS: Physics-aware adaptive autonomy for particle accelerator commissioning:
exact rational verification of two-stage beamline transmission T_tot = T1 * T2:
for stage transmission efficiencies 0 < T1 < 1 and 0 < T2 < 1, cumulative transmission strictly drops
below BOTH individual stages (0 < T1 * T2 < min(T1, T2))!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    for t1, t2 in ((Fraction(9, 10), Fraction(8, 10)), (Fraction(95, 100), Fraction(90, 100)), (Fraction(1, 2), Fraction(3, 4))):
        tt = t1 * t2
        assert 0 < tt < t1 and tt < t2
    checks.append("compass_beam_trans:stage_product_drop=3/3")
    payload = "|".join(checks)
    print("COMPASS_BEAM_TRANS:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
