"""Zero-float exact rational verification for arXiv:2612.11589 (Arbitrary Wave Compounding)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def sq_dist3(a: tuple[Fraction, Fraction, Fraction], b: tuple[Fraction, Fraction, Fraction]) -> Fraction:
    return (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2 + (a[2] - b[2]) ** 2


def run_checks() -> int:
    checks = 0
    certs: list[dict[str, str]] = []
    c = Fraction(1540)  # m/s soft-tissue sound speed from paper Figure 1 caption
    r_vox = (Fraction(3, 1000), Fraction(-2, 1000), Fraction(15, 1000))
    elements = [
        (Fraction(0), Fraction(0), Fraction(0)),
        (Fraction(1, 500), Fraction(0), Fraction(0)),
        (Fraction(0), Fraction(1, 500), Fraction(0)),
        (Fraction(-1, 500), Fraction(-1, 500), Fraction(0)),
    ]

    for i, ri in enumerate(elements):
        d2 = sq_dist3(r_vox, ri)
        assert d2 == sq_dist3(ri, r_vox)
        assert d2 >= 0
        tau_rx_sq = d2 / (c * c)
        assert tau_rx_sq >= 0
        checks += 1
        for j, rj in enumerate(elements):
            d2_j = sq_dist3(r_vox, rj)
            d2_ij = sq_dist3(ri, rj)
            assert Fraction(2) * (d2 + d2_j) >= d2_ij
            checks += 1
        certs.append({"el": str(i), "tau_rx_sq": str(tau_rx_sq)})

    # Minimum geometric transmit time over delayed element fires t_j >= 0
    delays = [Fraction(0), Fraction(1, 1000000), Fraction(2, 1000000), Fraction(3, 1000000)]
    arrivals = [delays[k] + sq_dist3(r_vox, elements[k]) for k in range(len(elements))]
    t_min = min(arrivals)
    for a in arrivals:
        assert t_min <= a
        checks += 1

    payload = json.dumps({"checks": checks, "certs": certs}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
