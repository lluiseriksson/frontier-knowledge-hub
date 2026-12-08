"""Zero-float exact rational verification for arXiv:2612.11707 (StayPut Superchips)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def f_out(w_d2h: Fraction, t_f: Fraction, act_bytes: Fraction) -> Fraction:
    return min(Fraction(1), (w_d2h * t_f) / act_bytes)


def beta_ratio(eta_k: Fraction, p_peak: Fraction, w_h2d: Fraction) -> Fraction:
    return (eta_k * p_peak) / w_h2d


def run_checks() -> int:
    checks = 0
    certs: list[dict[str, str]] = []

    w_d2h = Fraction(450)  # GB/s NVLink-C2C
    w_h2d = Fraction(450)
    for t_f in (Fraction(1, 10), Fraction(1, 5), Fraction(1, 2)):
        cap_thresh = w_d2h * t_f
        for act in (cap_thresh / 2, cap_thresh, cap_thresh * 2, cap_thresh * 4):
            fo = f_out(w_d2h, t_f, act)
            assert 0 <= fo <= 1
            if act <= cap_thresh:
                assert fo == 1
            else:
                assert fo == cap_thresh / act < 1
            retained = 1 - fo
            assert fo * act <= cap_thresh and fo + retained == 1
            checks += 2

    # Monotonicity in A and W_d2h
    assert f_out(Fraction(450), Fraction(1, 10), Fraction(90)) >= f_out(Fraction(450), Fraction(1, 10), Fraction(120))
    assert f_out(Fraction(500), Fraction(1, 10), Fraction(100)) >= f_out(Fraction(400), Fraction(1, 10), Fraction(100))
    checks += 2

    # Read-back ratio beta_k = eta_k * P_peak / W_h2d
    p_peak = Fraction(1000)
    for eta in (Fraction(1, 4), Fraction(1, 2), Fraction(3, 4)):
        b1 = beta_ratio(eta, p_peak, w_h2d)
        b2 = beta_ratio(eta, p_peak, w_h2d + 50)
        assert b1 > b2 > 0
        checks += 1

    certs.append({"f_out_90": str(f_out(w_d2h, Fraction(1, 10), Fraction(90))), "beta_half": str(beta_ratio(Fraction(1, 2), p_peak, w_h2d)), "checks": str(checks)})
    digest = hashlib.sha256(json.dumps(certs, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
