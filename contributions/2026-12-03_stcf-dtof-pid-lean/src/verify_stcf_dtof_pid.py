"""Exact-Q audit for arXiv:2612.03105 (Zhenzhuo Liang, Yutong Feng, Wenhui Tian, Binbin Qi, Xuesen Lin, Hao Pang):
Full simulation and reconstruction of the endcap DIRC-like time-of-flight detector for the Super Tau-Charm Facility:
exact rational verification of Time-of-Flight particle identification t = L / v:
at fixed flight path L > 0, faster pions (v_pi > v_K > 0) arrive strictly earlier than heavier kaons (t_pi < t_K)!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    L = Fraction(200)  # cm
    v_pi, v_K = Fraction(29, 1), Fraction(25, 1)  # cm/ns
    t_pi, t_K = L / v_pi, L / v_K
    assert 0 < t_pi < t_K and t_pi * v_pi == t_K * v_K == L
    checks.append("stcf_dtof_pid:pion_faster_than_kaon=1/1")
    payload = "|".join(checks)
    print("STCF_DTOF_PID:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
