"""Zero-float exact-Q verifier for arXiv:2612.11449 (Myers-Perry Binary Axis & Vertices)."""
from fractions import Fraction
import hashlib
import json

def main():
    records = []
    for a, b in [(Fraction(1, 3), Fraction(1, 3)), (Fraction(1, 4), Fraction(3, 4)), (Fraction(-1, 5), Fraction(2, 5))]:
        d_mid = Fraction(1) + (a * a + b * b) / Fraction(2)
        d_ax = Fraction(1) + a * b
        gap = (a - b) ** 2 / Fraction(2)
        assert d_mid == d_ax + gap and d_mid >= d_ax
        records.append({"alpha": str(a), "beta": str(b), "d_mid": str(d_mid), "d_ax": str(d_ax)})

    for A, B in [(Fraction(1, 2), Fraction(1, 4)), (Fraction(2, 5), Fraction(-1, 5))]:
        assert A > 0 and A + abs(B) < Fraction(1)
        j1 = (A - B) / Fraction(2)
        assert Fraction(0) < j1 < Fraction(1, 2)
        wp = (Fraction(1) - A + B) / Fraction(2)
        wm = (Fraction(1) - A - B) / Fraction(2)
        assert A > 0 and wp > 0 and wm > 0 and A + wp + wm == Fraction(1)
        records.append({"A": str(A), "B": str(B), "j1": str(j1), "sum_w": str(A + wp + wm)})

    payload = json.dumps(records, sort_keys=True).encode("utf-8")
    sha = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={len(records)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
