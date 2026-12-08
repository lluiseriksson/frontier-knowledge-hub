"""Zero-float exact-Q verifier for arXiv:2612.11457 (LECAT Path Differential Identity)."""
from fractions import Fraction
import hashlib
import json

def blend_y(U, C, lam):
    return U + lam * (C - U)

def main():
    records = []
    cases = [
        (Fraction(1, 2), Fraction(3, 2), Fraction(1, 4), Fraction(1, 10), Fraction(-1, 5), Fraction(1, 8)),
        (Fraction(-1, 3), Fraction(4, 3), Fraction(2, 5), Fraction(1, 6), Fraction(1, 3), Fraction(-1, 10)),
        (Fraction(2, 1), Fraction(5, 1), Fraction(1, 2), Fraction(0), Fraction(1, 4), Fraction(1, 4)),
    ]
    for U, C, lam, dU, dC, dlam in cases:
        Y0 = blend_y(U, C, lam)
        Y1 = blend_y(U + dU, C + dC, lam + dlam)
        dY_exact = Y1 - Y0
        dY_tan = dU + lam * (dC - dU) + (C - U) * dlam
        rem = dlam * (dC - dU)
        assert dY_exact - dY_tan == rem
        # Exact endpoint sanity
        assert blend_y(U, C, Fraction(0)) == U and blend_y(U, C, Fraction(1)) == C
        records.append({"dY_exact": str(dY_exact), "dY_tan": str(dY_tan), "rem": str(rem)})

    payload = json.dumps(records, sort_keys=True).encode("utf-8")
    sha = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={len(records)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
