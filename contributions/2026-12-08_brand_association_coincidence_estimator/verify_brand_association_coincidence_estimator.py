"""Zero-float exact-Q verifier for arXiv:2612.11509 (Brand Association Coincidence Estimator)."""
from fractions import Fraction
import hashlib
import json

def coincidence_self(counts):
    m = sum(counts)
    num = sum(n * (n - 1) for n in counts)
    den = m * (m - 1)
    val = Fraction(num, den)
    assert Fraction(0) <= val <= Fraction(1)
    return val

def main():
    records = []
    # 1. Exact coincidence estimator evaluations across category frequency histograms
    histograms = [
        [5, 0, 0],          # complete concentration -> A(c,c) = 1
        [1, 1, 1, 1],       # all distinct draws -> A(c,c) = 0
        [4, 2, 1],          # M=7 -> (12+2+0)/(42) = 14/42 = 1/3
        [6, 3, 1, 0],       # M=10 -> (30+6+0)/(90) = 36/90 = 2/5
        [10, 5, 5],         # M=20 -> (90+20+20)/380 = 130/380 = 13/38
    ]
    for h in histograms:
        acc = coincidence_self(h)
        if h == [5, 0, 0]:
            assert acc == Fraction(1)
        if h == [1, 1, 1, 1]:
            assert acc == Fraction(0)
        records.append({"counts": h, "A_cc": str(acc)})

    # 2. Cross-category probability dot product A(c, d) = sum q_cb * q_db in [0, 1]
    q_c = [Fraction(1, 2), Fraction(1, 3), Fraction(1, 6)]
    q_d = [Fraction(1, 4), Fraction(1, 2), Fraction(1, 4)]
    assert sum(q_c) == Fraction(1) and sum(q_d) == Fraction(1)
    a_cd = sum(a * b for a, b in zip(q_c, q_d))
    assert Fraction(0) <= a_cd <= Fraction(1)
    records.append({"A_cd": str(a_cd)})

    payload = json.dumps(records, sort_keys=True).encode("utf-8")
    sha = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={len(records)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
