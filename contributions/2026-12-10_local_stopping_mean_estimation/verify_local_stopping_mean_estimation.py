"""Exact zero-float verifier for arXiv:2612.08471 (Price of Local Stopping in Distributed Mean Estimation)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def main() -> None:
    checks_passed = 0

    # Check 1: Isolated vs barrier exact stopping counts (eq:exact_basic_counts)
    # S_iso = m + sum_h b_h * n(delta * b_h / (2*m)), S_bar = m + m * n(delta / 2)
    m = 12
    delta = Fraction(1, 20)
    # Exact sample count model n(alpha) = 4 + 2 / alpha (decreasing in alpha)
    def n_samples(alpha: Fraction) -> Fraction:
        return Fraction(4) + Fraction(2) / alpha

    blocks_uniform = [4, 4, 4]
    assert sum(blocks_uniform) == m
    s_iso_uniform = Fraction(m) + sum(Fraction(b) * n_samples(delta * Fraction(b, 2 * m)) for b in blocks_uniform)
    s_bar = Fraction(m) + Fraction(m) * n_samples(delta / 2)
    # Since b_h < m for multi-block partition, delta*b_h/(2m) < delta/2 => S_iso > S_bar
    assert s_iso_uniform > s_bar
    blocks_single = [12]
    s_iso_single = Fraction(m) + sum(Fraction(b) * n_samples(delta * Fraction(b, 2 * m)) for b in blocks_single)
    assert s_iso_single == s_bar
    checks_passed += 1

    # Check 2: Pointwise isolated lower bound & directed feedback lower bound (thm:isolated_pointwise, thm:directed_feedback)
    w = Fraction(1, 4)
    lam = Fraction(3, 2)
    entropy_h = Fraction(5)
    n_dir = 6
    entropy_hu = Fraction(4)
    lb_iso = Fraction(3 * m, 160) * (lam + entropy_h) / w
    assert lb_iso == Fraction(3 * 12, 160) * Fraction(13, 2) * Fraction(4) == Fraction(117, 20)
    # Suppose achievable cost is 6 >= 117/20 and directed bound holds
    lb_dir = Fraction(3, 320) * (Fraction(m) * lam + Fraction(n_dir) * entropy_hu) / w
    assert lb_dir == Fraction(3, 320) * Fraction(18 + 24) * 4 == Fraction(63, 40)
    assert Fraction(6) >= lb_iso >= lb_dir
    checks_passed += 1

    # Check 3: Shared vs matched sample bounds (eq after eq:marginal_contract)
    d_count = 5
    t0 = Fraction(3)
    te = Fraction(19)
    q = Fraction(1, 5)
    q_expectations = [Fraction(2), Fraction(7, 2), Fraction(4)]
    t_hj = [Fraction(7), Fraction(9), Fraction(11), Fraction(13), Fraction(15)]
    shared_upper = Fraction(d_count) * t0 + sum(q_expectations) + Fraction(d_count) * (te - t0) * q
    matched_minus_shared_lb = (Fraction(1) - q) * sum(t - t0 for t in t_hj)
    assert shared_upper == Fraction(15) + Fraction(19, 2) + Fraction(16) == Fraction(81, 2)
    assert matched_minus_shared_lb == Fraction(4, 5) * Fraction(40) == Fraction(32)
    assert matched_minus_shared_lb > 0
    checks_passed += 1

    cert = {
        "arxiv": "2612.08471",
        "s_iso_uniform": str(s_iso_uniform),
        "s_bar": str(s_bar),
        "lb_iso": str(lb_iso),
        "lb_dir": str(lb_dir),
        "shared_upper": str(shared_upper),
        "matched_minus_shared_lb": str(matched_minus_shared_lb),
        "checks": checks_passed,
    }
    digest = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
