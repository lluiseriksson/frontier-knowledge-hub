"""Exact-Q verifier for arXiv:2612.10783 (D2-OGM Ray Transmittance & Dual-Domain Boundary)."""
from fractions import Fraction
import hashlib
import json

PAPER = "arXiv:2612.10783"
TITLE = "D2-OGM: Dual-Domain Occupancy Grid Mapping"


def check_volumetric_ray_conservation() -> dict:
    # Eq. (eq:ray_hit), (eq:ray_transmit):
    # y_hat_k = b_k * x_{k-1}, x_k = (1 - b_k) * x_{k-1}, x_0 = 1
    b = [Fraction(1, 5), Fraction(1, 3), Fraction(1, 4), Fraction(2, 5), Fraction(1, 2)]
    x = Fraction(1, 1)
    hits = []
    for bk in b:
        assert Fraction(0) <= bk <= Fraction(1)
        yk = bk * x
        x_next = (Fraction(1) - bk) * x
        assert yk + x_next == x
        hits.append(yk)
        x = x_next
    assert sum(hits) + x == Fraction(1, 1)
    assert all(h >= 0 for h in hits) and x >= 0
    return {
        "name": "volumetric_ray_conservation",
        "hits": [str(h) for h in hits],
        "residual_transmittance": str(x),
        "pass": True,
    }


def check_cartesian_forward_product_identity() -> dict:
    # Eq. (eq:cart_forward_sensor): p_{t,K} = q_{t,K} * prod_{k=1}^{K-1}(1 - q_{t,k})
    q = [Fraction(1, 6), Fraction(1, 4), Fraction(2, 7), Fraction(3, 5)]
    trans = Fraction(1, 1)
    p = []
    for qk in q:
        p.append(qk * trans)
        trans *= Fraction(1, 1) - qk
    prod_prev = Fraction(1, 1)
    for k in range(len(q) - 1):
        prod_prev *= Fraction(1, 1) - q[k]
    assert p[-1] == q[-1] * prod_prev
    assert sum(p) + trans == Fraction(1, 1)
    return {"name": "cartesian_forward_product_identity", "p_last": str(p[-1]), "pass": True}


def check_boundary_relu_difference() -> dict:
    # Eq. b(m_p) = ReLU(m_p - S_N m_p) >= 0, bounded above by m_p when S_N m_p >= 0
    m = [Fraction(3, 4), Fraction(1, 2), Fraction(1, 8), Fraction(5, 8)]
    s_n = [Fraction(1, 2), Fraction(3, 4), Fraction(1, 8), Fraction(0, 1)]
    b = [max(Fraction(0), mp - sn) for mp, sn in zip(m, s_n)]
    for mp, sn, bp in zip(m, s_n, b):
        assert bp >= 0
        if sn >= 0 and mp >= 0:
            assert bp <= mp
        if mp <= sn:
            assert bp == 0
    return {"name": "boundary_relu_difference", "b_vals": [str(v) for v in b], "pass": True}


def main() -> None:
    checks = [
        check_volumetric_ray_conservation(),
        check_cartesian_forward_product_identity(),
        check_boundary_relu_difference(),
    ]
    payload = {"paper": PAPER, "title": TITLE, "checks": checks}
    cert_sha256 = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={len(checks)}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
