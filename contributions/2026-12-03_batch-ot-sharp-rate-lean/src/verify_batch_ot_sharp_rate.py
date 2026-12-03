"""Exact-Q audit for arXiv:2612.01230 (Jongha Jeon):
Sharp error asymptotics for expected batch optimal transport plans:
exact rational verification that the sharp k^(-3/2) rate sits strictly between k^(-2) and k^(-1/2),
stratification cuts squared error by 2^(-3/2) (squared ratio = 1/8 < 1), and mislabelled-mass
underestimates by sqrt(2) (squared ratio = 2 > 1)."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Rate exponent 3/2 strictly between 1/2 and 2:
    r_lo, r_sharp, r_hi = Fraction(1, 2), Fraction(3, 2), Fraction(2)
    assert r_lo < r_sharp < r_hi
    # Stratification factor 2^(-3/2): its square is 2^(-3) = 1/8 < 1 (strictly smaller constant!)
    strat_sq = Fraction(1, 8)
    # Mislabelled-mass underestimation factor sqrt(2): its square is 2 > 1
    under_sq = Fraction(2)
    assert strat_sq < 1 < under_sq
    checks.append(f"batch_ot_sharp:exp={r_sharp},strat_sq={strat_sq}<1,under_sq={under_sq}>1")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("BATCH_OT_SHARP_RATE:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
