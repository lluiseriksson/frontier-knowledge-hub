"""Exact-Q audit for arXiv:2612.01082 (Benson Tsz Kin Leung):
Artificial Intelligence, Screening, and the Promotion Pipeline:
exact rational verification of AI junior-output skill-compression & screening-signal erosion:
when generative AI boosts low-ability junior output by delta_L > delta_H >= 0 (raising low-ability
workers MORE than high-ability workers), the observable talent gap shrinks strictly:
(y_H + delta_H) - (y_L + delta_L) == (y_H - y_L) - (delta_L - delta_H) < y_H - y_L,
strictly lowering signal-to-noise informativeness of junior performance for senior promotion!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Pre-AI junior outputs: high-ability y_H = 10, low-ability y_L = 4 (gap = 6).
    # AI boosts low-ability by +4 (to 8) and high-ability by +1 (to 11) -> gap drops 6 -> 3 (halved!)
    yH, yL = Fraction(10), Fraction(4)
    dH, dL = Fraction(1), Fraction(4)
    assert dL > dH >= 0
    gap_pre = yH - yL
    gap_ai = (yH + dH) - (yL + dL)
    assert gap_ai == gap_pre - (dL - dH) < gap_pre
    # Squared signal-to-noise ratio (gap^2 / sigma^2) drops by exact factor (gap_ai / gap_pre)^2 == 1/4!
    assert (gap_ai ** 2) / (gap_pre ** 2) == Fraction(1, 4) < Fraction(1)
    checks.append("ai_promo_screen:gap_shrink_6_to_3=1/1,snr_quarter=1/1")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("AI_PROMO_SCREEN:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
