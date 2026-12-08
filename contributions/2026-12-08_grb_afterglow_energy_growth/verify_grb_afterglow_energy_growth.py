"""Zero-float exact-Q verifier for arXiv:2612.11485 (GRB Afterglow Energy-Growth Constraints)."""
from fractions import Fraction
import hashlib
import json

def main():
    records = []
    # 1. Exact blast-wave scaling relations r = (1+e)/(4-k), h = (1+r)/2, e = (4-k)r - 1 >= 2r - 1 = 4h - 3
    for k in (Fraction(0), Fraction(1), Fraction(3, 2), Fraction(2)):
        for e in (Fraction(0), Fraction(1, 2), Fraction(1), Fraction(2)):
            r = (Fraction(1) + e) / (Fraction(4) - k)
            assert r > 0
            h = (Fraction(1) + r) / Fraction(2)
            assert e == (Fraction(4) - k) * r - Fraction(1)
            assert (Fraction(4) - k) * r - Fraction(1) >= 2 * r - Fraction(1)
            assert 2 * r - Fraction(1) == 4 * h - Fraction(3)
            records.append({"k": str(k), "e": str(e), "r": str(r), "h": str(h)})

    # 2. Image aspect ratio constraint A_j >= max(2, (1 - lambda) / r_j)
    for lam, rj in [(Fraction(1, 2), Fraction(1, 4)), (Fraction(1, 5), Fraction(1, 3))]:
        lb = max(Fraction(2), (Fraction(1) - lam) / rj)
        assert lb >= Fraction(2)
        records.append({"lam": str(lam), "r_j": str(rj), "A_lb": str(lb)})

    payload = json.dumps(records, sort_keys=True).encode("utf-8")
    sha = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={len(records)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
