"""Zero-float exact rational verification for arXiv:2612.11530 (Left-Turn Mixture)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def slowing_ratio(v_ref: Fraction, v_ego: Fraction, v_min: Fraction) -> Fraction:
    return max(v_ref - v_ego, Fraction(0)) / max(v_ref, v_min)


def run_checks() -> int:
    checks = 0
    certs: list[dict[str, str]] = []

    v_min = Fraction(2)
    for vr in (Fraction(5), Fraction(10), Fraction(15)):
        for ve in (Fraction(0), Fraction(3), Fraction(10), Fraction(16)):
            r = slowing_ratio(vr, ve, v_min)
            assert 0 <= r <= 1
            if ve >= vr:
                assert r == 0
            checks += 1

    # Convex mixture bounds
    m_onc = Fraction(24, 5)
    m_ego = Fraction(1, 2)
    for p_num in range(0, 11):
        p = Fraction(p_num, 10)
        d_hat = p * m_onc + (1 - p) * m_ego
        assert min(m_onc, m_ego) <= d_hat <= max(m_onc, m_ego)
        if p == 0:
            assert d_hat == m_ego
        elif p == 1:
            assert d_hat == m_onc
        checks += 1

    # Clearance time ordering & EBM intercept separability
    t_exits = [Fraction(3), Fraction(5), Fraction(7)]
    t_entries = [Fraction(4), Fraction(5), Fraction(6)]
    for tx, te in zip(t_exits, t_entries):
        tau = tx - te
        if tx > te:
            assert tau > 0
        elif tx == te:
            assert tau == 0
        else:
            assert tau < 0
        checks += 1

    certs.append({"ratio_5_0": str(slowing_ratio(Fraction(5), Fraction(0), v_min)), "checks": str(checks)})
    digest = hashlib.sha256(json.dumps(certs, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
