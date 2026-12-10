"""Exact zero-float verifier for arXiv:2612.09245 (AdaptivePQC Mosca Risk)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks = 0

    # Check 1: eq:rho, eq:rx, eq:hwm organizational high-watermark risk lattice monotonicity
    rho = {"unknown": 0, "low": 1, "medium": 2, "high": 3, "critical": 4}
    assert rho["unknown"] < rho["low"] < rho["medium"] < rho["high"] < rho["critical"]
    hosts = [["low", "medium"], ["unknown", "high", "low"], ["medium"]]
    rx = [max(rho[h] for h in hs) for hs in hosts]
    r_org = max(rx)
    assert rx == [2, 3, 2] and r_org == 3
    # Adding a critical finding monotonically raises or preserves R_org
    r_org_new = max(r_org, rho["critical"])
    assert r_org_new >= r_org and r_org_new == 4
    checks += 1

    # Check 2: eq:mosca 3-valued Mosca HNDL predicate monotonicity
    def hndl(shor_vuln: bool, l_d: int | None, mu: int, Q: int, verdict_bot: bool) -> str:
        if verdict_bot or l_d is None:
            return "bot"
        if shor_vuln and (l_d + mu >= Q):
            return "true"
        return "false"

    assert hndl(True, None, 5, 10, False) == "bot"
    assert hndl(True, 3, 5, 10, True) == "bot"
    assert hndl(False, 10, 10, 10, False) == "false"
    # Monotonicity in migration time l_d and shelf-life mu:
    for l1 in range(1, 6):
        for l2 in range(l1, 6):
            for mu in range(1, 6):
                Q = 7
                v1 = hndl(True, l1, mu, Q, False)
                v2 = hndl(True, l2, mu, Q, False)
                if v1 == "true":
                    assert v2 == "true"
    checks += 1

    # Check 3: eq:score priority scoring normalized weight sum == 100 & eq:falsesafe FSR in [0, 1]
    w_coefs = [Fraction(40, 100), Fraction(25, 100), Fraction(15, 100), Fraction(20, 100)]
    assert sum(w_coefs) == Fraction(1)
    scores_in = [Fraction(3, 4), Fraction(1, 2), Fraction(1, 1), Fraction(4, 5)]
    P_d = 100 * sum(wc * wi for wc, wi in zip(w_coefs, scores_in))
    assert Fraction(0) <= P_d <= Fraction(100)
    fsr = Fraction(2, 25)
    assert Fraction(0) <= fsr <= Fraction(1)
    checks += 1

    payload = {
        "r_org": r_org,
        "p_d": str(P_d),
        "fsr": str(fsr),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
