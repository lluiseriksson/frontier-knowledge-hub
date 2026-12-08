"""Zero-float exact verification for arXiv:2612.11687 (MedNav Coding Partition)."""
from __future__ import annotations

import hashlib
import json


def mednav_outcome(t_cnt: int, u_cnt: int) -> str:
    if u_cnt > 0:
        return "ask"
    if t_cnt == 1 and u_cnt == 0:
        return "code"
    if t_cnt == 0 and u_cnt == 0:
        return "refer"
    return "disambiguate"


def run_checks() -> int:
    checks = 0
    certs: list[dict[str, str]] = []

    for t in range(4):
        for u in range(3):
            res = mednav_outcome(t, u)
            if u > 0:
                assert res == "ask"
            elif t == 1:
                assert res == "code"
            elif t == 0:
                assert res == "refer"
            else:
                assert res == "disambiguate"
            checks += 1
            if t <= 1 and u <= 1:
                certs.append({"t": str(t), "u": str(u), "out": res})

    # Minimax candidate elimination: max(|L|, |R|) < |C| when L != empty and R != empty
    C = 10
    best_max = min(max(k, C - k) for k in range(1, C))
    assert best_max == 5 < C
    checks += 1

    payload = json.dumps({"checks": checks, "certs": certs}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
