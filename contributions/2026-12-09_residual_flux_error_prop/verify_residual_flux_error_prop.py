"""Exact-Q verifier for arXiv:2612.11043 (HI residual gas error propagation variance law)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_hi_variance(f_hal: Fraction, f_tot: Fraction, sig_tot: Fraction, sig_hal: Fraction) -> dict[str, str]:
    assert f_tot > 0 and sig_tot >= 0 and sig_hal >= 0 and 0 <= f_hal <= f_tot
    df_dtot = f_hal / (f_tot * f_tot)
    df_dhal = -Fraction(1, 1) / f_tot
    sig_res_sq = (df_dtot * sig_tot) ** 2 + (df_dhal * sig_hal) ** 2
    num_expected = (f_hal * sig_tot) ** 2 + (f_tot * sig_hal) ** 2
    assert sig_res_sq * (f_tot ** 4) == num_expected
    assert sig_res_sq >= (sig_hal / f_tot) ** 2
    return {
        "res_frac": str(1 - f_hal / f_tot),
        "sig_res_sq": str(sig_res_sq),
        "num_expected": str(num_expected),
    }


def main() -> None:
    cases = [
        (Fraction(1, 2), Fraction(2, 1), Fraction(1, 5), Fraction(1, 10)),
        (Fraction(0, 1), Fraction(4, 1), Fraction(1, 2), Fraction(1, 4)),
        (Fraction(3, 4), Fraction(1, 1), Fraction(1, 8), Fraction(1, 8)),
    ]
    out = [check_hi_variance(*c) for c in cases]
    assert out[0]["res_frac"] == "3/4" and out[1]["sig_res_sq"] == "1/256"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
