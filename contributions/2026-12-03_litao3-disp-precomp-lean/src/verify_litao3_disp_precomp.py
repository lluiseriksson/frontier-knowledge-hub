"""Exact-Q audit for arXiv:2612.00792 (Xinyang Yu, Miao Deng, Siyu Lu, Xinyu Hao, Yuhang Li et al.):
A high-speed lithium tantalate transmitter with non-volatile dispersion pre-compensation:
exact rational verification of quadratic spectral-phase dispersion pre-compensation & pulse-broadening
cancellation: a fiber link with accumulated group-velocity dispersion D_link = beta2 * L broadens
squared pulse width as tau_out^2 = tau_0^2 + ((D_pre + D_link) / tau_0)^2 >= tau_0^2, attaining
the exact transform-limited minimum tau_out^2 == tau_0^2 UNIQUELY when D_pre == -D_link!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    tau0_sq = Fraction(4)  # tau_0 = 2 ps
    d_link = Fraction(6)   # accumulated fiber dispersion
    # Exact non-volatile pre-compensation D_pre == -D_link restores minimum width tau_0^2 == 4:
    for d_pre in (Fraction(-10), Fraction(-6), Fraction(-3), Fraction(0), Fraction(4)):
        tau_out_sq = tau0_sq + ((d_pre + d_link) ** 2) / tau0_sq
        assert tau_out_sq >= tau0_sq
        assert (tau_out_sq == tau0_sq) == (d_pre == -d_link)
    checks.append("litao3_disp_precomp:exact_cancel_min=5/5")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("LITAO3_DISP_PRECOMP:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
