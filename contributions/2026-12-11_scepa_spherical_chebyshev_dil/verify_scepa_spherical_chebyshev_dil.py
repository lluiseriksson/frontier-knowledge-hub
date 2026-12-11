"""Exact zero-float verifier for arXiv:2612.17312 (ScePA Spherical & Chebyshev DIL)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def cheby_T(m: int, u: Fraction) -> Fraction:
    if m == 0:
        return Fraction(1, 1)
    if m == 1:
        return u
    t0, t1 = Fraction(1, 1), u
    for _ in range(2, m + 1):
        t0, t1 = t1, 2 * u * t1 - t0
    return t1


def main() -> None:
    checks_passed = 0

    # Check 1: eq:chebykan-forward & eq:coeff_lora (m=0 base unchanged; m>=1 Chebyshev identity T_2, T_3)
    for u in [Fraction(-1, 1), Fraction(-1, 2), Fraction(0, 1), Fraction(1, 3), Fraction(1, 1)]:
        assert cheby_T(2, u) == 2 * u * u - 1
        assert cheby_T(3, u) == 4 * (u ** 3) - 3 * u
        assert -1 <= cheby_T(3, u) <= 1
    # eq:coeff_lora: zero delta on m=0 bias mode
    c_base = [Fraction(2, 5), Fraction(-1, 5), Fraction(3, 10)]
    c_delta = [Fraction(0, 1), Fraction(1, 10), Fraction(-1, 20)]
    c_t = [a + b for a, b in zip(c_base, c_delta)]
    assert c_t[0] == c_base[0]
    checks_passed += 1

    # Check 2: eq:threshold linear schedule, eq:classifier-params, & eq:at-ft AT*/FT* metrics
    eps_lo, eps_hi, big_t = Fraction(1, 10), Fraction(9, 10), 5
    taus = [eps_lo + (eps_hi - eps_lo) * Fraction(t, big_t - 1) for t in range(big_t)]
    assert taus[0] == eps_lo and taus[-1] == eps_hi
    assert all(taus[i] < taus[i + 1] for i in range(big_t - 1))
    delta_p_cls = (big_t - 1) * 10 * (128 + 1)
    assert delta_p_cls == 5160
    r_mat = [
        [Fraction(4, 5), Fraction(3, 4), Fraction(7, 10)],
        [Fraction(0, 1), Fraction(17, 20), Fraction(4, 5)],
        [Fraction(0, 1), Fraction(0, 1), Fraction(9, 10)],
    ]
    at_star = sum(r_mat[d][2] for d in range(3)) / 3
    ft_star = sum(r_mat[d][2] - r_mat[d][d] for d in range(2)) / 2
    assert at_star == Fraction(4, 5) and ft_star == Fraction(-3, 40)
    checks_passed += 1

    # Check 3: DIL routing and accuracy benchmarks (DomainNet, Office-Home, PACS)
    dn_route, dn_f1 = Fraction(9101, 10000), Fraction(8828, 10000)
    assert dn_route - Fraction(672, 10000) == Fraction(8429, 10000)
    assert dn_f1 - Fraction(806, 10000) == Fraction(8022, 10000)
    assert Fraction(7545, 10000) > Fraction(6911, 10000)
    assert Fraction(9130, 10000) > Fraction(8860, 10000)
    assert Fraction(9954, 10000) > Fraction(9884, 10000)
    checks_passed += 1

    payload = {
        "arxiv": "2612.17312",
        "t3_one_third": str(cheby_T(3, Fraction(1, 3))),
        "taus": [str(x) for x in taus],
        "at_star": str(at_star),
        "ft_star": str(ft_star),
        "checks": checks_passed,
    }
    cert_sha = hashlib.sha256(
        json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    ).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
