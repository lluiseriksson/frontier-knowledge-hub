"""Zero-float exact-Q verifier for arXiv:2612.11476 (Linear Bandit Support Function)."""
from fractions import Fraction
import hashlib
import itertools
import json

def main():
    records = []
    cube3 = list(itertools.product([Fraction(-1), Fraction(1)], repeat=3))
    h_cube = lambda th: max(sum(xi * ti for xi, ti in zip(x, th)) for x in cube3)
    thetas = [
        (Fraction(1, 2), Fraction(-3, 4), Fraction(2, 5)),
        (Fraction(-1, 3), Fraction(5, 6), Fraction(1, 4)),
    ]
    for th in thetas:
        val = h_cube(th)
        l1 = sum(abs(t) for t in th)
        assert val == l1 and h_cube(tuple(3 * t for t in th)) == 3 * val
        records.append({"theta": [str(t) for t in th], "h_cube": str(val)})

    th_sum = tuple(a + b for a, b in zip(thetas[0], thetas[1]))
    assert h_cube(th_sum) <= h_cube(thetas[0]) + h_cube(thetas[1])
    records.append({"subadditivity": str(h_cube(th_sum))})

    for u in (Fraction(0), Fraction(1, 2), Fraction(-1, 2), Fraction(1), Fraction(-1)):
        err = abs(abs(u) - (Fraction(1, 8) + u * u))
        assert err <= Fraction(1, 8)
    records.append({"cheb_deg2_max_err": "1/8"})

    payload = json.dumps(records, sort_keys=True).encode("utf-8")
    sha = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={len(records)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
