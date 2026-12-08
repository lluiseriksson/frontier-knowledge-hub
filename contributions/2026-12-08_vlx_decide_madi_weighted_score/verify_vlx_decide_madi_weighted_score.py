"""Zero-float exact-Q verifier for arXiv:2612.11416 (VLX-Decide MADI & Chance Adjustment)."""
from fractions import Fraction
import hashlib
import json

def norm_score(a_b, c_b):
    assert Fraction(0) <= c_b < Fraction(1)
    return min(Fraction(1), max(Fraction(0), (a_b - c_b) / (Fraction(1) - c_b)))

def main():
    records = []
    # 1. Chance-adjusted score normalization in [0, 1]
    for a_b, c_b in [
        (Fraction(1, 5), Fraction(1, 4)),  # below chance -> 0
        (Fraction(1, 4), Fraction(1, 4)),  # at chance -> 0
        (Fraction(5, 8), Fraction(1, 4)),  # midpoint -> 1/2
        (Fraction(1, 1), Fraction(1, 4)),  # perfect -> 1
        (Fraction(9, 10), Fraction(1, 2)), # 0.80
    ]:
        s_b = norm_score(a_b, c_b)
        assert Fraction(0) <= s_b <= Fraction(1)
        if a_b <= c_b:
            assert s_b == Fraction(0)
        if a_b == Fraction(1):
            assert s_b == Fraction(1)
        records.append({"a_b": str(a_b), "c_b": str(c_b), "s_b": str(s_b)})

    # 2. Exact collapse MADI = (6 * MADI_6 + 100 * S_gen) / 7 == (100/7) * (sum S_1..6 + S_gen)
    S_cap = [Fraction(3, 5), Fraction(4, 5), Fraction(7, 10), Fraction(9, 10), Fraction(1, 2), Fraction(4, 5)]
    S_gen = Fraction(3, 4)
    madi_6 = Fraction(100, 6) * sum(S_cap)
    madi_raw = (6 * madi_6 + 100 * S_gen) / Fraction(7)
    madi_unif = Fraction(100, 7) * (sum(S_cap) + S_gen)
    assert madi_raw == madi_unif and Fraction(0) <= madi_raw <= Fraction(100)
    records.append({"MADI_6": str(madi_6), "MADI": str(madi_raw)})

    payload = json.dumps(records, sort_keys=True).encode("utf-8")
    sha = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={len(records)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
