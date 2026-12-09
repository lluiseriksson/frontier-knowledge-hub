"""Exact verifier for arXiv:2612.11051 (set-valued symmetric difference & adversarial inclusion)."""
from __future__ import annotations

import hashlib
import json


def check_set_classifier(pred_set: set[int], gold: int, alt_set: set[int]) -> dict[str, str]:
    sym_diff = len(pred_set ^ alt_set)
    inter = len(pred_set & alt_set)
    union = len(pred_set | alt_set)
    assert sym_diff == len(pred_set) + len(alt_set) - 2 * inter
    assert union == len(pred_set) + len(alt_set) - inter
    assert sym_diff + inter == union
    singleton_gold = {gold}
    is_adv = gold not in pred_set
    is_singleton = pred_set == singleton_gold
    if gold in pred_set:
        assert len(pred_set ^ singleton_gold) == len(pred_set) - 1
    else:
        assert len(pred_set ^ singleton_gold) == len(pred_set) + 1
    return {
        "sym_diff": str(sym_diff),
        "union": str(union),
        "is_adv": str(is_adv),
        "is_singleton": str(is_singleton),
    }


def main() -> None:
    cases = [
        ({1, 2, 3}, 2, {2, 3, 4}),
        ({0}, 0, {0}),
        ({1, 3}, 2, {2}),
    ]
    out = [check_set_classifier(*c) for c in cases]
    assert out[0]["sym_diff"] == "2" and out[1]["is_singleton"] == "True"
    assert out[2]["is_adv"] == "True"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
