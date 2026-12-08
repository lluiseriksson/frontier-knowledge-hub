"""Zero-float exact-Q verifier for arXiv:2612.11455 (Sparse Topology Consensus)."""
from fractions import Fraction
import hashlib
import json

def main():
    records = []
    floor = Fraction(1, 1000)
    raw_rs = [Fraction(-1, 5), Fraction(3, 5), Fraction(4, 5)]
    r_bars = [max(r, floor) for r in raw_rs]
    assert all(rb >= floor > 0 for rb in r_bars)
    tot = sum(r_bars)
    alphas = [rb / tot for rb in r_bars]
    assert sum(alphas) == Fraction(1) and all(Fraction(0) < a <= Fraction(1) for a in alphas)

    P_self = [Fraction(1, 2), Fraction(1, 3), Fraction(1, 6)]
    P_nbrs = [
        [Fraction(1, 3), Fraction(1, 3), Fraction(1, 3)],
        [Fraction(2, 5), Fraction(2, 5), Fraction(1, 5)],
        [Fraction(1, 10), Fraction(3, 5), Fraction(3, 10)],
    ]
    assert sum(P_self) == Fraction(1)
    assert all(sum(p) == Fraction(1) for p in P_nbrs)

    for eta in (Fraction(0), Fraction(1, 4), Fraction(1, 2), Fraction(1)):
        agg = [sum(alphas[j] * P_nbrs[j][c] for j in range(3)) for c in range(3)]
        assert sum(agg) == Fraction(1)
        P_next = [eta * P_self[c] + (1 - eta) * agg[c] for c in range(3)]
        assert sum(P_next) == Fraction(1) and all(Fraction(0) <= x <= Fraction(1) for x in P_next)
        records.append({"eta": str(eta), "P_next": [str(x) for x in P_next]})

    payload = json.dumps(records, sort_keys=True).encode("utf-8")
    sha = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={len(records)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
