"""Exact rational verifier for arXiv:2612.11354 (Harvest-Now, Forge-Later trust windows)."""
from __future__ import annotations

from fractions import Fraction
import hashlib


def x_eff(u: int, x_a: Fraction, y_a: Fraction) -> Fraction:
    return x_a if u == 0 else min(x_a, y_a)


def exposure_window(u: int, x_a: Fraction, y_a: Fraction, tau_a: Fraction, z: Fraction) -> Fraction:
    if tau_a >= 1:
        return Fraction(0)
    return max(Fraction(0), x_eff(u, x_a, y_a) - z)


def main() -> None:
    checks = 0
    transcript: list[str] = []

    # 1. Exhaustive iff characterization over exact rational grids (u in {0, 1}, X, Y, Z, tau)
    xs = [Fraction(2028), Fraction(2032), Fraction(2038)]
    ys = [Fraction(2029), Fraction(2034), Fraction(2040)]
    zs = [Fraction(2027), Fraction(2032), Fraction(2035), Fraction(2042)]
    taus = [Fraction(1, 2), Fraction(1), Fraction(3, 2)]

    for u in (0, 1):
        for xa in xs:
            for ya in ys:
                for za in zs:
                    for ta in taus:
                        w = exposure_window(u, xa, ya, ta, za)
                        assert w >= 0
                        if u == 0:
                            expected_pos = (xa > za) and (ta < 1)
                        else:
                            expected_pos = (xa > za) and (ya > za) and (ta < 1)
                        assert (w > 0) == expected_pos
                        # Antitonicity in Z: Z1 <= Z2 => W(Z2) <= W(Z1)
                        assert exposure_window(u, xa, ya, ta, za + 1) <= w
                        checks += 2
    transcript.append(f"grid_checks={checks}")

    # 2. Interval bracket [W_a^-, W_a^+] with Y_a^- <= Y_a <= Y_a^+ and classification partition
    # Test all 3 regimes: definitely exposed, uncertain, clear
    cases = [
        (Fraction(2038), Fraction(2034), Fraction(2036), Fraction(2030), Fraction(1, 2), "exposed"),
        (Fraction(2038), Fraction(2031), Fraction(2036), Fraction(2033), Fraction(1, 2), "uncertain"),
        (Fraction(2031), Fraction(2030), Fraction(2035), Fraction(2033), Fraction(1, 2), "clear"),
        (Fraction(2040), Fraction(2040), Fraction(2042), Fraction(2030), Fraction(1), "clear"),
    ]
    for xa, ymin, ymax, za, ta, label in cases:
        assert ymin <= ymax
        w_lo = exposure_window(1, xa, ymin, ta, za)
        w_hi = exposure_window(1, xa, ymax, ta, za)
        assert 0 <= w_lo <= w_hi
        if label == "exposed":
            assert w_lo > 0
        elif label == "uncertain":
            assert w_lo == 0 and w_hi > 0
        else:
            assert w_hi == 0
        # Also test non-updatable (u=0) upper bounds updatable (u=1): W_1(Z) <= W_0(Z) always!
        w_u0 = exposure_window(0, xa, ymax, ta, za)
        assert w_hi <= w_u0
        checks += 2
        transcript.append(f"band_{label}:{w_lo}..{w_hi}<={w_u0}")

    cert_sha256 = hashlib.sha256("|".join(transcript).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
