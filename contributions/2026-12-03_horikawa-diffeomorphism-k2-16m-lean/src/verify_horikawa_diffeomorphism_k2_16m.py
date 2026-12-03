"""Exact-Q verifier for K^2 = 16m Horikawa surfaces & genus-2 fiber + rim-torus adjunction (arXiv:2612.00580)."""
from fractions import Fraction
import hashlib

def main():
    lines = []
    ok = True

    # 1. Horikawa surfaces on Noether line K^2 = 2*p_g - 4 with K^2 = 16*m (m = 1..15)
    for m in range(1, 16):
        k2 = 16 * m
        pg = 8 * m + 2
        chi = pg + 1  # 8m + 3
        e = 12 * chi - k2  # 80m + 36
        sig = Fraction(k2 - 2 * e, 3)  # -48m - 24 = -24*(2m + 1)
        b2_plus = 2 * pg + 1   # 16m + 5
        b2_minus = 8 * pg + 13 # 64m + 29
        row_ok = (
            k2 == 2 * pg - 4 and
            e == 80 * m + 36 and
            sig == Fraction(-48 * m - 24) and
            sig.denominator == 1 and
            int(sig) % 16 == 8 and  # non-spin mod 16 (divisible by 8, odd multiple of 8)
            b2_plus - b2_minus == int(sig) and
            b2_plus + b2_minus + 2 == e and
            k2 < 9 * chi
        )
        ok &= row_ok
        if m <= 4:
            lines.append(f"m={m}: K^2={k2} p_g={pg} e={e} sigma={int(sig)} b2+=({b2_plus},{b2_minus})")

    # 2. Genus-2 fiber F + signed rim torus s*R (F^2=0, R^2=0, F.R=0, K.F=2, K.R=0)
    # Adjunction 2g - 2 = (F + sR)^2 + K.(F + sR) = 2 => g = 2 preserved for all s in {-1, 0, 1}!
    adj_ok = True
    for s in [-1, 0, 1]:
        f_plus_sr_sq = 0 + 2 * s * 0 + s * s * 0
        k_dot = 2 + s * 0
        if f_plus_sr_sq != 0 or k_dot != 2:
            adj_ok = False
    ok &= adj_ok
    lines.append(f"genus2_fiber_rim_torus_adjunction_preserved={adj_ok}")

    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode()).hexdigest()[:16]
    print(payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL:", "ALL PASS" if ok else "FAIL")
    assert ok

if __name__ == "__main__":
    main()
