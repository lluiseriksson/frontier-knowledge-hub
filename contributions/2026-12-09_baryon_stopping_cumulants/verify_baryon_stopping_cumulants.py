"""Exact pure-stdlib zero-float verifier for arXiv:2612.10170 (Baryon Stopping Cumulants)."""
from fractions import Fraction
import hashlib
import json


def stopping_cumulants_exact(bs: int, alpha_s: Fraction, pbar: Fraction,
                             alpha_p: Fraction, omega_b: Fraction, fq: Fraction,
                             k4_q: Fraction) -> dict:
    """Verify binomial baryon stopping, pair-production, and deconfinement mixing cumulants."""
    one = Fraction(1)
    k1_b = alpha_s * bs
    k2_b = bs * alpha_s * (one - alpha_s)
    k3_b = bs * alpha_s * (one - alpha_s) * (one - 2 * alpha_s)
    k4_b = bs * alpha_s * (one - alpha_s) * (one - 6 * alpha_s * (one - alpha_s))
    k2_pair = 2 * pbar * (one - alpha_p)
    k4_pair = 2 * pbar * (one - alpha_p) * (one + 6 * alpha_p * (one - alpha_p) * (omega_b - one))
    k4_stop = (one - fq) * k4_b + fq * k4_q
    assert bs > 0
    assert k4_b == k2_b * (one - 6 * k2_b / bs)
    assert k2_b >= 0 and k2_pair >= 0
    return {
        "k1_b": str(k1_b),
        "k2_b": str(k2_b),
        "k3_b": str(k3_b),
        "k4_b": str(k4_b),
        "k2_pair": str(k2_pair),
        "k4_pair": str(k4_pair),
        "k4_stop": str(k4_stop),
    }


def main() -> None:
    r1 = stopping_cumulants_exact(40, Fraction(1, 8), Fraction(6, 5), Fraction(1, 3), Fraction(5, 4), Fraction(1, 5), Fraction(12))
    r2 = stopping_cumulants_exact(24, Fraction(1, 2), Fraction(2), Fraction(1, 2), Fraction(1), Fraction(0), Fraction(0))
    r3 = stopping_cumulants_exact(16, Fraction(3, 4), Fraction(1), Fraction(1, 4), Fraction(3, 2), Fraction(1, 2), Fraction(4))

    assert Fraction(r1["k4_b"]) > 0
    assert Fraction(r2["k3_b"]) == 0
    assert Fraction(r2["k4_b"]) == Fraction(-3)
    assert Fraction(r3["k4_b"]) < 0

    payload = json.dumps({"paper": "2612.10170", "r1": r1, "r2": r2, "r3": r3}, sort_keys=True)
    cert_sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
