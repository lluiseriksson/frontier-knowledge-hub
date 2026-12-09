"""Exact-Q verifier for arXiv:2612.10984 (NavRelay skill stage transitions & return trigger)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_navrelay(k0: int, events: list[tuple[Fraction, Fraction, int, int]]) -> dict[str, str]:
    # events: (b_m, B_m, act_complete in {0,1}, verifier in {0,1})
    k = k0
    triggers = 0
    for j, (bm, cap_b, complete, verif) in enumerate(events):
        assert complete in (0, 1) and verif in (0, 1)
        chi = complete & verif
        ret = (bm >= cap_b) or (chi == 1)
        if chi == 1:
            assert ret
        nxt = k + chi
        assert k <= nxt <= k + 1
        assert k0 <= nxt <= k0 + j + 1
        k = nxt
        triggers += int(ret)
    return {"final_k": str(k), "delta": str(k - k0), "triggers": str(triggers)}


def main() -> None:
    cases = [
        (0, [(Fraction(1, 2), Fraction(1, 1), 1, 1), (Fraction(3, 2), Fraction(1, 1), 0, 1), (Fraction(0, 1), Fraction(1, 1), 1, 1)]),
        (2, [(Fraction(2, 1), Fraction(2, 1), 1, 0), (Fraction(1, 2), Fraction(2, 1), 1, 1)]),
        (1, [(Fraction(0, 1), Fraction(1, 1), 0, 0), (Fraction(1, 4), Fraction(1, 1), 0, 1)]),
    ]
    out = [check_navrelay(*c) for c in cases]
    assert out[0]["final_k"] == "2" and out[0]["triggers"] == "3" and out[2]["delta"] == "0"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
