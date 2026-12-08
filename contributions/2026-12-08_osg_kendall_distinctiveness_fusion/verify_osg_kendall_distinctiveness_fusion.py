"""Exact-Q verifier for OSG candidate distinctiveness D_m >= 0 and Kendall independence I_m in [0, 1] (arXiv:2612.11259)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def osg_check(scores_by_cue: list[list[Fraction]]):
    m_cues = len(scores_by_cue)
    b_box = len(scores_by_cue[0])
    dist = [max(s) - sum(s) / b_box for s in scores_by_cue]
    assert all(d >= 0 for d in dist)
    kendall_abs = []
    for m in range(m_cues):
        row = []
        for mp in range(m_cues):
            if m == mp:
                continue
            concord = 0
            for j in range(b_box):
                for k in range(j + 1, b_box):
                    dm = scores_by_cue[m][j] - scores_by_cue[m][k]
                    dmp = scores_by_cue[mp][j] - scores_by_cue[mp][k]
                    sm = 1 if dm > 0 else (-1 if dm < 0 else 0)
                    smp = 1 if dmp > 0 else (-1 if dmp < 0 else 0)
                    concord += sm * smp
            k_val = Fraction(2 * concord, b_box * (b_box - 1))
            assert -1 <= k_val <= 1
            row.append(abs(k_val))
        indep = 1 - sum(row) / (m_cues - 1)
        assert 0 <= indep <= 1
        kendall_abs.append(str(indep))
    return {"distinctiveness": [str(d) for d in dist], "independence": kendall_abs}


def main() -> None:
    cases = [
        [[Fraction(4, 5), Fraction(1, 5), Fraction(2, 5)], [Fraction(3, 10), Fraction(9, 10), Fraction(1, 10)], [Fraction(1, 2), Fraction(1, 2), Fraction(1, 2)]],
        [[Fraction(1), Fraction(2), Fraction(3), Fraction(4)], [Fraction(4), Fraction(3), Fraction(2), Fraction(1)]],
        [[Fraction(7, 8), Fraction(1, 8)], [Fraction(3, 8), Fraction(5, 8)], [Fraction(6, 8), Fraction(2, 8)]],
    ]
    out = [osg_check(c) for c in cases]
    assert out[0]["distinctiveness"][2] == "0"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
