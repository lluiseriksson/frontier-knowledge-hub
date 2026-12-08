"""Zero-float exact-Q verifier for arXiv:2612.11374 (GPU Inference Energy & ITL)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def avg_power(p_idle: Fraction, p_busy: Fraction, p_off: Fraction, u: Fraction, lam_frac: Fraction) -> Fraction:
    assert Fraction(0) <= u <= Fraction(1) and Fraction(0) <= lam_frac <= Fraction(1)
    assert p_idle <= p_busy <= p_off
    return p_idle + (p_busy - p_idle) * u + (p_off - p_busy) * lam_frac


def itl_workload(itl_b: Fraction, b: Fraction, ell: Fraction, ell_wc: Fraction, m_kv: Fraction, bw: Fraction) -> Fraction:
    assert bw > 0 and b >= 0 and m_kv >= 0
    return itl_b + b * (ell - ell_wc) * m_kv / bw


def main() -> None:
    cases = [
        (Fraction(60), Fraction(280), Fraction(350), Fraction(1, 2), Fraction(2, 5), Fraction(12), Fraction(16), Fraction(1024), Fraction(512), Fraction(1, 2), Fraction(1000)),
        (Fraction(70), Fraction(300), Fraction(400), Fraction(1, 1), Fraction(1, 1), Fraction(15), Fraction(32), Fraction(2048), Fraction(2048), Fraction(1, 4), Fraction(2000)),
        (Fraction(50), Fraction(250), Fraction(320), Fraction(0, 1), Fraction(0, 1), Fraction(10), Fraction(8), Fraction(256), Fraction(512), Fraction(1, 2), Fraction(1600)),
    ]
    digests = []
    for p_idle, p_busy, p_off, u, lf, itl_b, b, ell, ell_wc, m_kv, bw in cases:
        p = avg_power(p_idle, p_busy, p_off, u, lf)
        assert p_idle <= p <= p_off
        assert avg_power(p_idle, p_busy, p_off, Fraction(0), Fraction(0)) == p_idle
        assert avg_power(p_idle, p_busy, p_off, Fraction(1), Fraction(1)) == p_off
        itl = itl_workload(itl_b, b, ell, ell_wc, m_kv, bw)
        assert itl_workload(itl_b, b, ell_wc, ell_wc, m_kv, bw) == itl_b
        digests.append({"p": f"{p.numerator}/{p.denominator}", "itl": f"{itl.numerator}/{itl.denominator}"})

    cert = hashlib.sha256(json.dumps(digests, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={len(cases)}")
    print(f"CERT_SHA256={cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
