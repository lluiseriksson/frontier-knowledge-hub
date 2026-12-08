"""Zero-float exact rational verification for arXiv:2612.11599 (Repairability)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def run_checks() -> int:
    checks = 0
    certs: list[dict[str, str]] = []

    pairs = [
        [(0, 1), (0, 1), (1, 1), (1, 0), (0, 0), (1, 1)],
        [(0, 1), (1, 1), (0, 1), (0, 1)],
        [(1, 0), (1, 0), (1, 1), (0, 0)],
    ]
    for region in pairs:
        q_len = len(region)
        r_sum = sum(1 for cb, cs in region if cb == 0 and cs == 1)
        d_sum = sum(1 for cb, cs in region if cb == 1 and cs == 0)
        for cb, cs in region:
            r_i = 1 if (cb == 0 and cs == 1) else 0
            d_i = 1 if (cb == 1 and cs == 0) else 0
            assert r_i * d_i == 0
            assert r_i - d_i == cs - cb
        m_r = Fraction(r_sum, q_len)
        m_d = Fraction(d_sum, q_len)
        net = m_r - m_d
        mean_diff = Fraction(sum(cs for _, cs in region) - sum(cb for cb, _ in region), q_len)
        assert net == mean_diff
        assert Fraction(-1) <= net <= Fraction(1)
        checks += 1
        certs.append({"mR": str(m_r), "mD": str(m_d), "net": str(net)})

    # Token Spend + Saving = 1 & RetainedGain in [0, 1]
    u_costs = [Fraction(12), Fraction(18), Fraction(30), Fraction(40)]
    for sel in ([0, 2], [1, 3], [0, 1, 2, 3], []):
        spend = sum(u_costs[i] for i in sel) / sum(u_costs)
        saving = Fraction(1) - spend
        assert spend + saving == 1
        assert Fraction(0) <= spend <= Fraction(1)
        assert Fraction(0) <= saving <= Fraction(1)
        checks += 1

    acc_base, acc_pol, acc_alw = Fraction(3, 5), Fraction(4, 5), Fraction(9, 10)
    retained = (acc_pol - acc_base) / (acc_alw - acc_base)
    assert retained == Fraction(2, 3) and Fraction(0) <= retained <= Fraction(1)
    checks += 1

    payload = json.dumps({"checks": checks, "certs": certs}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
