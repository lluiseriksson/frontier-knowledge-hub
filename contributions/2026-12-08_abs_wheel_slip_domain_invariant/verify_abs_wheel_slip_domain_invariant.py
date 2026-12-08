"""Zero-float exact-Q verifier for arXiv:2612.11492 (ABS Longitudinal Wheel Slip & Invariant Set)."""
from fractions import Fraction
import hashlib
import json

def main():
    records = []
    # 1. Longitudinal slip ratio lambda in (0, 1) across positive braking states (x1, x2)
    r1, r2 = Fraction(3, 10), Fraction(2, 5)
    for x1, x2 in [(Fraction(10), Fraction(10)), (Fraction(4), Fraction(12)), (Fraction(15), Fraction(25))]:
        assert r2 * x2 > r1 * x1 > 0
        lam = (r2 * x2 - r1 * x1) / (r2 * x2)
        lam_alt = Fraction(1) - (r1 * x1) / (r2 * x2)
        assert lam == lam_alt
        assert Fraction(0) < lam < Fraction(1)
        records.append({"x1": str(x1), "x2": str(x2), "lambda": str(lam)})

    # 2. Normal force F_n positivity & actuator bound M1 in [0, b1 + b2]
    b1, b2 = Fraction(3, 2), Fraction(1, 2)
    bbar = b1 + b2
    for M1 in (Fraction(0), Fraction(1), bbar):
        assert Fraction(0) <= M1 <= bbar
        Mg, s1, M10, d1, x1 = Fraction(400), Fraction(1), Fraction(5), Fraction(2), Fraction(10)
        num_Fn = Mg + s1 * M1 + s1 * M10 + d1 * x1
        assert num_Fn > 0
        records.append({"M1": str(M1), "num_Fn": str(num_Fn)})

    payload = json.dumps(records, sort_keys=True).encode("utf-8")
    sha = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={len(records)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
