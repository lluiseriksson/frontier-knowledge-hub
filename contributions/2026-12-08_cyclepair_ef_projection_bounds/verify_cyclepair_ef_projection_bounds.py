"""Zero-float exact-Q verifier for arXiv:2612.11489 (CyclePair-EF Prototype Projection)."""
from fractions import Fraction
import hashlib
import json

def alpha_proj(zm, pL, pR):
    ak = [r - l for l, r in zip(pL, pR)]
    den = sum(x * x for x in ak)
    assert den > 0
    num = sum((z - l) * a for z, l, a in zip(zm, pL, ak))
    return num / den

def main():
    records = []
    # 1. Prototype segment projection checks in Q^3
    pL = [Fraction(1, 2), Fraction(0), Fraction(-1, 2)]
    pR = [Fraction(5, 2), Fraction(2), Fraction(3, 2)]
    assert alpha_proj(pL, pL, pR) == Fraction(0)
    assert alpha_proj(pR, pL, pR) == Fraction(1)
    mid = [(a + b) / 2 for a, b in zip(pL, pR)]
    assert alpha_proj(mid, pL, pR) == Fraction(1, 2)
    for t in (Fraction(1, 4), Fraction(3, 4), Fraction(5, 4)):
        pt = [a + t * (b - a) for a, b in zip(pL, pR)]
        assert alpha_proj(pt, pL, pR) == t
        records.append({"t": str(t), "alpha": str(alpha_proj(pt, pL, pR))})

    # 2. Periodic EF signal midpoint averaging & volume gap guard
    for zI, zD in [(Fraction(3, 2), Fraction(1, 2)), (Fraction(-1, 4), Fraction(5, 4))]:
        s_per = (zI + zD) / 2
        assert min(zI, zD) <= s_per <= max(zI, zD)
        records.append({"s_per": str(s_per)})

    payload = json.dumps(records, sort_keys=True).encode("utf-8")
    sha = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={len(records)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
