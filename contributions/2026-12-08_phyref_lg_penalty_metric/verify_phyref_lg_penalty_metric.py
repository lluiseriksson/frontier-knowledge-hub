"""Exact-Q verifier for PhyRef J&F_present and false-positive penalized J&F_LG = J&F_present * (1 - N_fp/T) (arXiv:2612.11192)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def phyref_check(scores_present: list[Fraction], total_frames: int, n_fp: int):
    assert total_frames > 0 and len(scores_present) > 0 and len(scores_present) + n_fp <= total_frames
    assert all(0 <= s <= 1 for s in scores_present)
    jf_present = sum(scores_present) / len(scores_present)
    jf_lg = jf_present * (1 - Fraction(n_fp, total_frames))
    assert 0 <= jf_lg <= jf_present <= 1
    assert jf_present - jf_lg == jf_present * Fraction(n_fp, total_frames)
    return {"jf_present": str(jf_present), "jf_lg": str(jf_lg), "penalty": str(jf_present - jf_lg)}


def main() -> None:
    cases = [
        ([Fraction(4, 5), Fraction(3, 5)], 10, 2),
        ([Fraction(9, 10), Fraction(7, 10), Fraction(8, 10)], 12, 0),
        ([Fraction(1, 2), Fraction(1, 2)], 8, 4),
    ]
    out = [phyref_check(*c) for c in cases]
    assert out[1]["penalty"] == "0" and out[2]["jf_lg"] == "1/4"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
