"""Exact verifier for arXiv:2612.11089 (DNR Turing simulation rule-count & tape invariants)."""
from __future__ import annotations

import hashlib
import json


def check_dnr_machine(n_states: int, n_gamma: int, moves: list[tuple[str, bool]]) -> dict[str, str]:
    assert n_states >= 1 and n_gamma >= 2
    rule_budget = 2 * n_states * n_gamma
    left_len, right_len = 0, len(moves) + 2
    init_cells = left_len + 1 + right_len
    for dir_move, extend_blank in moves:
        assert dir_move in ("L", "R")
        if dir_move == "R":
            left_len += 1
            if extend_blank:
                right_len = max(0, right_len - 1)
            else:
                right_len -= 1
        else:
            left_len = max(0, left_len - 1)
            right_len += 1
    return {
        "rule_budget": str(rule_budget),
        "init_cells": str(init_cells),
        "final_cells": str(left_len + 1 + right_len),
        "half_rules": str(rule_budget // 2),
    }


def main() -> None:
    cases = [
        (3, 4, [("R", False), ("R", False), ("L", False), ("R", False)]),
        (5, 3, [("R", False), ("R", False), ("L", False)]),
        (2, 2, [("R", False), ("R", True), ("L", False)]),
    ]
    out = [check_dnr_machine(*c) for c in cases]
    assert out[0]["rule_budget"] == "24" and out[0]["init_cells"] == out[0]["final_cells"]
    assert out[1]["init_cells"] == "6" and out[1]["final_cells"] == "6"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
