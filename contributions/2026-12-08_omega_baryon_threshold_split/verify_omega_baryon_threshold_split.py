"""Exact-Q verifier for Omega baryon strong-decay Q-values into Xi(1530) Kbar vs Xi Kbar and decuplet spacing (arXiv:2612.11184)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def omega_threshold_check(m_res: Fraction, m_xi: Fraction, m_xi_star: Fraction, m_kbar: Fraction):
    q_xik = m_res - (m_xi + m_kbar)
    q_xistark = m_res - (m_xi_star + m_kbar)
    assert q_xik - q_xistark == m_xi_star - m_xi
    return {
        "q_xik": str(q_xik),
        "q_xistark": str(q_xistark),
        "open_xik": int(q_xik > 0),
        "open_xistark": int(q_xistark > 0),
    }


def main() -> None:
    m_xi = Fraction(1315, 1)
    m_xi_star = Fraction(1532, 1)
    m_k = Fraction(494, 1)
    cases = [
        (Fraction(20124, 10), m_xi, m_xi_star, m_k),
        (Fraction(2251, 1), m_xi, m_xi_star, m_k),
        (Fraction(167245, 100), m_xi, m_xi_star, m_k),
    ]
    out = [omega_threshold_check(*c) for c in cases]
    assert out[0]["open_xik"] == 1 and out[0]["open_xistark"] == 0
    assert out[1]["open_xik"] == 1 and out[1]["open_xistark"] == 1
    assert out[2]["open_xik"] == 0 and out[2]["open_xistark"] == 0
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
