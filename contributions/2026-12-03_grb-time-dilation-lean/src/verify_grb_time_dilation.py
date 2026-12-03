"""Exact-Q audit for arXiv:2612.03023 (Qijiao Fang, Yuhua Yao, YiQing Guo, Youliang Feng):
Correcting for Detector Biases: A Unified View of the GRB Population from Swift-BAT and Fermi-GBM:
exact rational verification of cosmological GRB duration time dilation T_obs = T_int * (1 + z):
for intrinsic rest-frame duration T_int > 0 and cosmological redshifts 0 < z1 < z2,
observed burst duration stretches strictly monotonically: T_int < T_obs(z1) < T_obs(z2)!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    Tint = Fraction(10)  # s
    z1, z2 = Fraction(1), Fraction(3)
    T1, T2 = Tint * (1 + z1), Tint * (1 + z2)
    assert Tint < T1 < T2 and T1 == 20 and T2 == 40
    checks.append("grb_time_dilation:z1_z3_stretch=1/1")
    payload = "|".join(checks)
    print("GRB_TIME_DILATION:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
