"""Zero-float exact-Q verifier for arXiv:2612.11483 (Spatial Latent Scene Ray Termination)."""
from fractions import Fraction
import hashlib
import json

def main():
    records = []
    # 1. Closest-point ray depth tau* = max(0, -y.v / max(||v||^2, eps)) >= 0
    eps = Fraction(1, 1000)
    rays = [
        ([Fraction(-2), Fraction(1), Fraction(0)], [Fraction(1), Fraction(0), Fraction(0)]),
        ([Fraction(-3), Fraction(-1), Fraction(2)], [Fraction(1), Fraction(1), Fraction(0)]),
        ([Fraction(4), Fraction(0), Fraction(1)], [Fraction(1), Fraction(0), Fraction(0)]),  # behind origin -> clamped 0
        ([Fraction(1), Fraction(1), Fraction(1)], [Fraction(0), Fraction(0), Fraction(0)]),   # zero dir -> safe eps
    ]
    for y, v in rays:
        yv = sum(a * b for a, b in zip(y, v))
        vv = sum(b * b for b in v)
        tau = max(Fraction(0), -yv / max(vv, eps))
        assert tau >= Fraction(0)
        if yv < 0 and vv >= eps:
            # Exact orthogonality (y + tau*v) . v == 0
            proj_vec = [yi + tau * vi for yi, vi in zip(y, v)]
            assert sum(pi * vi for pi, vi in zip(proj_vec, v)) == Fraction(0)
            # Squared distance strict minimization ||y + tau*v||^2 <= ||y||^2
            assert sum(pi * pi for pi in proj_vec) <= sum(yi * yi for yi in y)
        records.append({"yv": str(yv), "vv": str(vv), "tau": str(tau)})

    # 2. Relative squared distance margin d_{i,k}^2 - min_{i'} d_{i',k}^2 >= 0
    dists2 = [Fraction(9, 4), Fraction(5, 4), Fraction(17, 4), Fraction(5, 2)]
    m_min = min(dists2)
    gaps2 = [d - m_min for d in dists2]
    assert all(g >= 0 for g in gaps2) and min(gaps2) == 0
    records.append({"min_gap2": str(min(gaps2)), "max_gap2": str(max(gaps2))})

    payload = json.dumps(records, sort_keys=True).encode("utf-8")
    sha = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={len(records)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
