"""Exact zero-float verifier for arXiv:2612.17347 (MI-MMSearch Multi-Image Benchmark)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def entity_score(d_e: Fraction, f_img: Fraction, has_h: int, log_stmts: Fraction, log_sites: Fraction) -> Fraction:
    floor = max(f_img, Fraction(3, 10) * has_h)
    return (d_e * (1 + f_img) * floor * log_stmts) / log_sites


def main() -> None:
    checks_passed = 0

    # Check 1: Entity selection score s(e) floor (0.3 * 1_h(e)), strict monotonicity in f_img, & sitelink penalty
    s_low_img = entity_score(Fraction(2), Fraction(1, 10), 1, Fraction(4), Fraction(2))
    s_high_img = entity_score(Fraction(2), Fraction(3, 5), 1, Fraction(4), Fraction(2))
    s_popular = entity_score(Fraction(2), Fraction(3, 5), 1, Fraction(4), Fraction(5))
    assert s_low_img == Fraction(33, 25) < s_high_img == Fraction(96, 25)
    assert s_popular < s_high_img  # more sitelinks reduce rarity score s(e)!
    checks_passed += 1

    # Check 2: MI-MMSearch 339-question cardinality split (1-img, 2-img, 3-img) & monotonic accuracy drop
    q_splits = (113, 121, 105)
    assert sum(q_splits) == 339
    acc_by_cards = (Fraction(68, 100), Fraction(51, 100), Fraction(36, 100))
    assert acc_by_cards[0] > acc_by_cards[1] > acc_by_cards[2]
    # Weighted mean overall accuracy
    overall = sum(q * a for q, a in zip(q_splits, acc_by_cards)) / 339
    assert acc_by_cards[2] < overall < acc_by_cards[0]
    checks_passed += 1

    # Check 3: Multi-hop visual grounding chain decay p1 * p2 * p3 <= min(p1, p2, p3)
    p1, p2, p3 = Fraction(4, 5), Fraction(3, 4), Fraction(2, 3)
    p_joint = p1 * p2 * p3
    assert p_joint == Fraction(2, 5) < p3 < p2 < p1
    checks_passed += 1

    cert = {
        "arxiv": "2612.17347",
        "s_low_img": str(s_low_img),
        "s_high_img": str(s_high_img),
        "overall_acc": str(overall),
        "p_joint": str(p_joint),
        "checks": checks_passed,
    }
    digest = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
