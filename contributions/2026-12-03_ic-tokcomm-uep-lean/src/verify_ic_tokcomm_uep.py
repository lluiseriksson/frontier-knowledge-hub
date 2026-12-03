"""Exact-Q audit for arXiv:2612.02960 (Junyong Shin, Jinsung Park, Seung-Woo Ko,
Jihong Park, Yo-Seb Jeon):
IC-TokComm wireless image token communication: unequal error protection (UEP)
rearrangement advantage over uniform/reversed protection and adaptive rate savings."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Importance-ordered tokens: w1 = 4 (high importance), w2 = 1 (low importance)
    # UEP success probabilities: p1 = 9/10, p2 = 7/10; uniform average p_avg = 4/5
    w1, w2 = Fraction(4), Fraction(1)
    p1, p2 = Fraction(9, 10), Fraction(7, 10)
    p_avg = (p1 + p2) / 2
    val_uep = w1 * p1 + w2 * p2       # 36/10 + 7/10 = 43/10
    val_unif = (w1 + w2) * p_avg      # 5 * 4/5 = 4
    val_rev = w1 * p2 + w2 * p1       # 28/10 + 9/10 = 37/10
    assert val_uep > val_unif > val_rev
    assert val_uep - val_rev == (w1 - w2) * (p1 - p2) == Fraction(3, 5)
    assert val_uep - val_unif == (w1 - w2) * (p1 - p2) / 2 == Fraction(3, 10)
    checks.append(f"uep={val_uep}>unif={val_unif}>rev={val_rev}")

    # Coded-bit savings: k1 = 100 bits at rate r1 = 1/2 (200 coded bits),
    # k2 = 100 bits at higher rate r2 = 4/5 (125 coded bits) vs uniform r1 = 1/2 (400 coded bits)
    bits_uep = Fraction(100) / Fraction(1, 2) + Fraction(100) / Fraction(4, 5)  # 325
    bits_unif = Fraction(200) / Fraction(1, 2)                                  # 400
    assert bits_uep == 325 < 400 == bits_unif
    checks.append(f"coded_bits:uep={bits_uep}<unif={bits_unif},saved={bits_unif - bits_uep}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("IC_TOKCOMM_UEP:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
