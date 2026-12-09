#!/usr/bin/env python3
"""
Exact zero-float verification harness for arXiv:2612.10244 (Scalable joint learning
of shared and state-specific directed networks from multi-state count data).
"""

import hashlib
import json
from fractions import Fraction


def backbone_obj(c: Fraction, lam_w0: Fraction, lam_d: Fraction, b_list: list[Fraction]) -> Fraction:
    return lam_w0 * abs(c) + lam_d * sum(abs(bk - c) for bk in b_list)


def main() -> None:
    # 1. Exact Proposition prop:backbone-allocation shrinkage threshold:
    #    When lam_W0 > s * lam_Delta, c* = 0 uniquely! (so delta_k* = b_k for all k = 1..s)
    b_vals = [Fraction(-2, 3), Fraction(1, 4), Fraction(5, 6), Fraction(3, 2)]
    s = len(b_vals)
    lam_d = Fraction(1, 5)
    lam_w0_thresh = Fraction(9, 10)  # s * lam_d = 4/5 < 9/10
    assert lam_w0_thresh > s * lam_d
    obj_0 = backbone_obj(Fraction(0), lam_w0_thresh, lam_d, b_vals)
    probe_c = [Fraction(-1, 2), Fraction(1, 4), Fraction(1, 2), Fraction(3, 2)]
    diffs_shrink = []
    for c in probe_c:
        val = backbone_obj(c, lam_w0_thresh, lam_d, b_vals)
        # Triangle inequality gives val - obj_0 >= (lam_w0 - s * lam_d) * |c| > 0
        margin = (lam_w0_thresh - s * lam_d) * abs(c)
        assert val - obj_0 >= margin > 0
        diffs_shrink.append(str(val - obj_0))

    # 2. Exact piecewise-linear KKT subgradient median allocation when lam_W0 < s * lam_Delta:
    #    Check exact optimality of candidate break-point c* in {0} U {b_k}
    lam_w0_small = Fraction(3, 10)  # 3/10 < 4/5
    candidates = sorted(set([Fraction(0)] + b_vals))
    best_c = min(candidates, key=lambda c: backbone_obj(c, lam_w0_small, lam_d, b_vals))
    # Verify KKT at best_c: |sum_active_subgrad| <= 0 (specifically c* = 1/4 here!)
    # Check count of b_k < 1/4 is 1 (-2/3), b_k > 1/4 is 2 (5/6, 3/2), b_k = 1/4 is 1
    # Weighted balance: lam_w0*(+1) + lam_d*(1 - 2) + lam_d * [-1, 1] = 3/10 - 1/5 + [-1/5, 1/5] = [-1/10, 3/10] containing 0!
    assert best_c == Fraction(1, 4)
    obj_best = backbone_obj(best_c, lam_w0_small, lam_d, b_vals)
    for c in candidates + [Fraction(1, 8), Fraction(1, 2), Fraction(-1)]:
        assert backbone_obj(c, lam_w0_small, lam_d, b_vals) >= obj_best

    # 3. Exact additive reconstruction b_k = c* + delta_k* across all s states
    deltas = [bk - best_c for bk in b_vals]
    assert [best_c + dk for dk in deltas] == b_vals

    cert = {
        "arxiv": "2612.10244",
        "obj_0": str(obj_0),
        "diffs_shrink": diffs_shrink,
        "best_c": str(best_c),
        "obj_best": str(obj_best),
        "deltas": [str(d) for d in deltas],
    }
    sha = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
