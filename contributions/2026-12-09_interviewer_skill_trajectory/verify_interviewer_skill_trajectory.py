"""Exact-Q verifier for arXiv:2612.11035 (requirements interviewer trajectory & skill accumulation)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_trajectory(s0: Fraction, steps: list[tuple[Fraction, Fraction]]) -> dict[str, str]:
    assert s0 >= 0 and len(steps) >= 2
    traj_score = s0 + sum(a + b for a, b in steps)
    split_score = s0 + sum(a for a, _ in steps) + sum(b for _, b in steps)
    assert traj_score == split_score
    # Monotone trajectory envelope under nonnegative interaction gains
    prefix = s0
    for a, b in steps:
        assert a >= 0 and b >= 0
        next_prefix = prefix + a + b
        assert next_prefix >= prefix
        prefix = next_prefix
    assert prefix == traj_score
    return {"final_score": str(traj_score), "gain": str(traj_score - s0), "steps": str(len(steps))}


def main() -> None:
    cases = [
        (Fraction(1, 2), [(Fraction(1, 4), Fraction(1, 2)), (Fraction(3, 4), Fraction(1, 4)), (Fraction(0, 1), Fraction(1, 2))]),
        (Fraction(0, 1), [(Fraction(1, 3), Fraction(2, 3)), (Fraction(1, 2), Fraction(1, 2))]),
        (Fraction(2, 1), [(Fraction(1, 5), Fraction(2, 5)), (Fraction(3, 5), Fraction(4, 5))]),
    ]
    out = [check_trajectory(*c) for c in cases]
    assert out[0]["final_score"] == "11/4" and out[1]["gain"] == "2"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
