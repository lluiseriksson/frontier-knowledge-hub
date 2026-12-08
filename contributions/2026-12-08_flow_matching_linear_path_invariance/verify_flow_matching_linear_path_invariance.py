"""Zero-float exact-Q verifier for arXiv:2612.11458 (ACUC-FM Linear Flow Interpolation)."""
from fractions import Fraction
import hashlib
import json

def main():
    records = []
    eps = [Fraction(1, 2), Fraction(-3, 4), Fraction(2, 5)]
    y = [Fraction(5, 2), Fraction(1, 4), Fraction(-3, 5)]
    target_v = [yi - ei for yi, ei in zip(y, eps)]

    taus = [Fraction(0), Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), Fraction(1)]
    for tau in taus:
        zt = [(1 - tau) * ei + tau * yi for ei, yi in zip(eps, y)]
        for zi, ei, yi in zip(zt, eps, y):
            assert min(ei, yi) <= zi <= max(ei, yi)
        if tau == 0:
            assert zt == eps
        if tau == 1:
            assert zt == y
        # Exact displacement check z_t - z_0 == tau * (y - eps)
        disp = [zi - ei for zi, ei in zip(zt, eps)]
        assert disp == [tau * vi for vi in target_v]
        records.append({"tau": str(tau), "z0_coord": str(zt[0])})

    # Monotonicity across t1 <= t2 along path z_t2 - z_t1 = (t2 - t1)*(y - eps)
    t1, t2 = Fraction(1, 4), Fraction(3, 4)
    z1 = [(1 - t1) * ei + t1 * yi for ei, yi in zip(eps, y)]
    z2 = [(1 - t2) * ei + t2 * yi for ei, yi in zip(eps, y)]
    assert [a - b for a, b in zip(z2, z1)] == [(t2 - t1) * vi for vi in target_v]
    records.append({"increment_check": "PASS"})

    payload = json.dumps(records, sort_keys=True).encode("utf-8")
    sha = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={len(records)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
