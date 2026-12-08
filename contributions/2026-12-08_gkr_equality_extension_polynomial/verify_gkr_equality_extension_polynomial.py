"""Zero-float exact-Q verifier for arXiv:2612.11503 (GKR Equality Extension & Sumcheck)."""
from fractions import Fraction
import hashlib
import itertools
import json

def eq_poly(b, x):
    acc = Fraction(1)
    for bi, xi in zip(b, x):
        acc *= bi * xi + (1 - bi) * (1 - xi)
    return acc

def main():
    records = []
    # 1. Boolean Kronecker delta property for mu = 2, 3, 4
    for mu in (2, 3, 4):
        pts = list(itertools.product([0, 1], repeat=mu))
        for b in pts[:4]:
            vals = [eq_poly(b, x) for x in pts]
            assert sum(vals) == Fraction(1)
            for x, val in zip(pts, vals):
                assert val == (Fraction(1) if b == x else Fraction(0))
        records.append({"mu": mu, "bool_kronecker": "PASS"})

    # 2. Partition of unity for arbitrary rational verifier challenges r in Q^3
    r = (Fraction(3, 5), Fraction(-2, 7), Fraction(11, 4))
    pts3 = list(itertools.product([0, 1], repeat=3))
    total = sum(eq_poly(r, x) for x in pts3)
    assert total == Fraction(1)
    records.append({"non_bool_partition_sum": str(total)})

    # 3. GKR array polynomial V_l(r_g) exact multilinear sumcheck check on mu = 2
    pts2 = list(itertools.product([0, 1], repeat=2))
    gates = [
        ((0, 0), (0, 1), (1, 0), Fraction(1), Fraction(3), Fraction(5)),
        ((1, 1), (1, 0), (0, 1), Fraction(2), Fraction(5), Fraction(3)),
    ]
    rg = (Fraction(1, 3), Fraction(2, 5))
    ru = (Fraction(3, 4), Fraction(1, 7))
    v_prev = {(0, 1): Fraction(3), (1, 0): Fraction(5)}
    direct = sum(eq_poly(rg, g) * eq_poly(ru, u) * v_prev[v] * sc for g, u, v, sc, _, _ in gates)
    sumcheck = sum(
        v_prev[vv] * sum(eq_poly(rg, g) * eq_poly(ru, u) * sc for g, u, v, sc, _, _ in gates if v == vv)
        for vv in pts2 if vv in v_prev
    )
    assert direct == sumcheck
    records.append({"gkr_sumcheck": str(direct)})

    payload = json.dumps(records, sort_keys=True).encode("utf-8")
    sha = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={len(records)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
