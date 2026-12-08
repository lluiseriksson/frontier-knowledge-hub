"""Zero-float exact-Q verifier for arXiv:2612.11470 (Black-Box Model Equality Testing)."""
from fractions import Fraction
import hashlib
import json

def main():
    records = []
    # 1. Paired Bernoulli disagreement rate r = p0*(1-p1) + p1*(1-p0) in [0, 1] and r >= (p0-p1)^2
    pairs = [
        (Fraction(0), Fraction(0)),
        (Fraction(1), Fraction(0)),
        (Fraction(1, 2), Fraction(1, 2)),
        (Fraction(1, 3), Fraction(2, 3)),
        (Fraction(1, 5), Fraction(4, 5)),
        (Fraction(3, 8), Fraction(5, 8)),
    ]
    for p0, p1 in pairs:
        r = p0 * (1 - p1) + p1 * (1 - p0)
        assert Fraction(0) <= r <= Fraction(1)
        assert r == p1 * (1 - p0) + p0 * (1 - p1)
        # Disagreement gap r - (p0 - p1)^2 >= 0!
        # Since r = p0 + p1 - 2*p0*p1 >= (p0 - p1)^2 = p0^2 + p1^2 - 2*p0*p1 iff p0(1-p0) + p1(1-p1) >= 0!
        gap = r - (p0 - p1) ** 2
        assert gap == p0 * (1 - p0) + p1 * (1 - p1) >= 0
        records.append({"p0": str(p0), "p1": str(p1), "r": str(r), "gap": str(gap)})

    # 2. Logit difference shift invariance b(i, k) = (A_ik + lam) - (A_kk + lam) = A_ik - A_kk
    A0_ik, A0_kk, lam = Fraction(7, 4), Fraction(-1, 2), Fraction(11, 3)
    assert (A0_ik + lam) - (A0_kk + lam) == A0_ik - A0_kk
    records.append({"shift_invariant_logit_diff": str(A0_ik - A0_kk)})

    payload = json.dumps(records, sort_keys=True).encode("utf-8")
    sha = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={len(records)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
