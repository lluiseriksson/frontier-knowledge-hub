"""Exact-Q verifier for arXiv:2612.10768 (Conformal Regular Black Holes & DM Spike Slope)."""
from fractions import Fraction
import hashlib
import json

PAPER = "arXiv:2612.10768"
TITLE = "Massive-particle probes and dark-matter spikes around the conformal regular black holes"


def check_gondolo_silk_spike_slope() -> dict:
    # Eq. (eq:gs): gamma_sp = (9 - 2*gamma)/(4 - gamma) = 2 + 1/(4 - gamma)
    samples = []
    for g in [Fraction(0), Fraction(1, 2), Fraction(1), Fraction(3, 2), Fraction(2)]:
        g_sp = (Fraction(9) - 2 * g) / (Fraction(4) - g)
        assert g_sp == Fraction(2) + Fraction(1) / (Fraction(4) - g)
        assert g_sp >= Fraction(9, 4) > Fraction(2)
        samples.append((str(g), str(g_sp)))
    # Monotonicity on [0, 4)
    g1, g2 = Fraction(1, 2), Fraction(3, 2)
    sp1 = (Fraction(9) - 2 * g1) / (Fraction(4) - g1)
    sp2 = (Fraction(9) - 2 * g2) / (Fraction(4) - g2)
    assert sp2 - sp1 == (g2 - g1) / ((Fraction(4) - g1) * (Fraction(4) - g2)) > 0
    return {"name": "gondolo_silk_spike_slope", "samples": samples, "pass": True}


def check_conformal_factor_bounds() -> dict:
    # Eq. (eq:omega): r^2(x) = x^2 + l^2, factor = 1 + l^2 / r^2(x) in [1, 2]
    l_val = Fraction(3, 5)
    vals = []
    for x in [Fraction(0), Fraction(4, 5), Fraction(2)]:
        r_sq = x * x + l_val * l_val
        cf = Fraction(1) + (l_val * l_val) / r_sq
        assert Fraction(1) <= cf <= Fraction(2)
        vals.append(str(cf))
    assert Fraction(vals[0]) == Fraction(2)
    return {"name": "conformal_factor_bounds", "factors": vals, "pass": True}


def check_horizon_radius_shrinkage() -> dict:
    # Eq. (eq:horizon): x_h^2 = 4*M^2 - l^2 <= 4*M^2 when 0 <= l <= 2*M
    m, l_val = Fraction(5), Fraction(6)
    x_h_sq = 4 * m * m - l_val * l_val
    assert x_h_sq == Fraction(64) <= 4 * m * m == Fraction(100)
    assert x_h_sq > 0
    return {"name": "horizon_radius_shrinkage", "x_h_sq": str(x_h_sq), "pass": True}


def main() -> None:
    checks = [
        check_gondolo_silk_spike_slope(),
        check_conformal_factor_bounds(),
        check_horizon_radius_shrinkage(),
    ]
    payload = {"paper": PAPER, "title": TITLE, "checks": checks}
    cert_sha256 = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={len(checks)}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
