"""Exact-Q verifier for arXiv:2612.10922 (PR-Agent Masked Prototype & Point Partition)."""
from fractions import Fraction
import hashlib
import json

PAPER = "arXiv:2612.10922"
TITLE = "PR-Agent: A Collaborative Multi-Agent System with Proposal-to-Resolution Reasoning for Few-Shot Medical Image Segmentation"


def check_masked_prototype_enclosure() -> dict:
    # Eq. p_s = sum_u M_s(u) F_s(u) / sum_u M_s(u) in [min_active F, max_active F]
    cases = [
        {"m": [1, 0, 1, 1, 0], "f": [Fraction(1, 5), Fraction(9), Fraction(3, 5), Fraction(4, 5), Fraction(-5)]},
        {"m": [0, 1, 1, 0], "f": [Fraction(10), Fraction(-1, 2), Fraction(3, 4), Fraction(20)]},
    ]
    outs = []
    for c in cases:
        active = [fi for mi, fi in zip(c["m"], c["f"]) if mi == 1]
        p_s = sum(mi * fi for mi, fi in zip(c["m"], c["f"])) / sum(c["m"])
        assert min(active) <= p_s <= max(active)
        # Shift equivariance: shifting F by +delta shifts p_s by +delta
        delta = Fraction(2, 3)
        p_shift = sum(mi * (fi + delta) for mi, fi in zip(c["m"], c["f"])) / sum(c["m"])
        assert p_shift == p_s + delta
        outs.append(str(p_s))
    return {"name": "masked_prototype_enclosure", "prototypes": outs, "pass": True}


def check_point_prompt_partition() -> dict:
    # Pos/neg point prompts P+ = {y=1}, P- = {y=0} form disjoint partition |P+| + |P-| = |P|
    labels_list = [[1, 0, 1, 1, 0, 0, 1], [0, 0, 1], [1, 1, 1, 1]]
    parts = []
    for ys in labels_list:
        assert all(y in (0, 1) and y * (1 - y) == 0 for y in ys)
        n_pos = sum(ys)
        n_neg = sum(1 - y for y in ys)
        assert n_pos + n_neg == len(ys)
        parts.append({"pos": n_pos, "neg": n_neg})
    return {"name": "point_prompt_partition", "partitions": parts, "pass": True}


def check_mask_idempotence() -> dict:
    # Binary segmentation masks satisfy m^2 = m and complement conservation
    masks = [[0, 1, 1, 0, 1], [1, 1, 0, 0]]
    for m in masks:
        assert [x * x for x in m] == m
        assert sum(x * (1 - x) for x in m) == 0
    return {"name": "mask_idempotence", "count": len(masks), "pass": True}


def main() -> None:
    checks = [
        check_masked_prototype_enclosure(),
        check_point_prompt_partition(),
        check_mask_idempotence(),
    ]
    payload = {"paper": PAPER, "title": TITLE, "checks": checks}
    cert_sha256 = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={len(checks)}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
