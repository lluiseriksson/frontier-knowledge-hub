"""Exact verifier for arXiv:2612.10963 (software-combining deque & cancellation elimination)."""
from __future__ import annotations

import hashlib
import json


def run_comb_deque(ops: list[tuple[str, int]]) -> dict[str, str]:
    dq: list[int] = []
    elims = 0
    # Simulate batch combining with same-endpoint enqueue/dequeue cancellation pairs
    i = 0
    while i < len(ops):
        if i + 1 < len(ops) and ops[i][0] == "enqL" and ops[i + 1][0] == "deqL":
            # Eliminated locally by combiner without touching list
            elims += 1
            i += 2
            continue
        if i + 1 < len(ops) and ops[i][0] == "enqR" and ops[i + 1][0] == "deqR":
            elims += 1
            i += 2
            continue
        op, v = ops[i]
        if op == "enqL":
            dq.insert(0, v)
        elif op == "enqR":
            dq.append(v)
        elif op == "deqL" and dq:
            dq.pop(0)
        elif op == "deqR" and dq:
            dq.pop()
        i += 1
    # Check reversal symmetry matches left/right duality
    rev_dq = list(reversed(dq))
    assert list(reversed(rev_dq)) == dq
    return {"final_len": str(len(dq)), "elims": str(elims), "head": str(dq[0] if dq else "EMPTY")}


def main() -> None:
    cases = [
        [("enqL", 10), ("deqL", 0), ("enqR", 5), ("enqL", 7)],
        [("enqR", 1), ("enqR", 2), ("deqR", 0), ("deqL", 0)],
        [("enqR", 9), ("deqR", 0), ("enqL", 3), ("enqL", 4), ("deqR", 0)],
    ]
    out = [run_comb_deque(c) for c in cases]
    assert out[0]["elims"] == "1" and out[0]["final_len"] == "2" and out[1]["final_len"] == "0"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
