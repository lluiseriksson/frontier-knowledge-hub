"""Exact pure-stdlib zero-float verifier for arXiv:2612.10162 (Compander DFL Support Bins)."""
from fractions import Fraction
import hashlib
import json


def dfl_compander_check(probs: list[Fraction], raw_r: list[Fraction],
                        eps: Fraction, a_l: Fraction) -> dict:
    """Verify monotonic compander bins c_k = a_l * (b_k + eps * k) / denom and convex decode bounds."""
    assert len(probs) == len(raw_r) >= 2
    assert sum(probs, Fraction(0)) == Fraction(1)
    assert all(p >= 0 for p in probs)
    assert eps > 0 and a_l >= Fraction(3)

    b_seq: list[Fraction] = []
    cur = raw_r[0]
    for r in raw_r:
        if r > cur:
            cur = r
        b_seq.append(cur)

    tilde_c = [b_seq[k] + eps * k for k in range(len(raw_r))]
    denom = tilde_c[-1] - tilde_c[0]
    assert denom > 0
    bins = [a_l * (tc - tilde_c[0]) / denom for tc in tilde_c]
    assert bins[0] == Fraction(0) and bins[-1] == a_l
    strictly_increasing = all(bins[k] < bins[k + 1] for k in range(len(bins) - 1))
    d_hat = sum((p * c for p, c in zip(probs, bins)), Fraction(0))
    return {
        "strictly_increasing": strictly_increasing,
        "d_hat": str(d_hat),
        "in_support": Fraction(0) <= d_hat <= a_l,
        "a_l": str(a_l),
    }


def main() -> None:
    r1 = dfl_compander_check([Fraction(1, 4), Fraction(1, 2), Fraction(1, 4)],
                             [Fraction(1, 2), Fraction(1, 2), Fraction(1)], Fraction(1, 10), Fraction(4))
    r2 = dfl_compander_check([Fraction(0), Fraction(1, 3), Fraction(1, 3), Fraction(1, 3)],
                             [Fraction(1), Fraction(3, 2), Fraction(3, 2), Fraction(5, 2)], Fraction(1, 8), Fraction(6))
    # Support rule a_l = max(105/100 * Q_999, 3)
    q999 = Fraction(20, 7)  # 1.05 * 20/7 = 3 exactly
    a_bound = max(Fraction(21, 20) * q999, Fraction(3))
    r3 = dfl_compander_check([Fraction(1, 5), Fraction(4, 5)], [Fraction(0), Fraction(1)], Fraction(1, 16), a_bound)

    assert r1["strictly_increasing"] and r1["in_support"]
    assert r2["strictly_increasing"] and r2["in_support"]
    assert r3["strictly_increasing"] and r3["in_support"] and a_bound == Fraction(3)

    payload = json.dumps({"paper": "2612.10162", "r1": r1, "r2": r2, "r3": r3}, sort_keys=True)
    cert_sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
