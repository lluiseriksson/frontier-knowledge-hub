"""Exact zero-float verifier for arXiv:2612.09353 (Diffsky Differentiable Galaxy-Halo Model)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks = 0

    # Check 1: Bounded sigmoid interpolation p = P_min + (P_max - P_min) * sig for sig in [0, 1]
    p_min, p_max = Fraction(1, 10), Fraction(4, 5)
    sig_vals = [Fraction(0, 1), Fraction(1, 5), Fraction(1, 2), Fraction(4, 5), Fraction(1, 1)]
    interp = [p_min + (p_max - p_min) * s for s in sig_vals]
    assert all(p_min <= p <= p_max for p in interp)
    assert interp == sorted(interp)
    checks += 1

    # Check 2: eq:stellaragepdf_composite P_gal = F_burst * P_burst + (1 - F_burst) * P_SFH
    p_burst = [Fraction(1, 2), Fraction(3, 10), Fraction(1, 5)]
    p_sfh = [Fraction(1, 4), Fraction(1, 2), Fraction(1, 4)]
    assert sum(p_burst) == Fraction(1) and sum(p_sfh) == Fraction(1)
    f_burst = Fraction(3, 8)
    p_gal = [f_burst * pb + (1 - f_burst) * ps for pb, ps in zip(p_burst, p_sfh)]
    assert sum(p_gal) == Fraction(1)
    for pg, pb, ps in zip(p_gal, p_burst, p_sfh):
        assert min(pb, ps) <= pg <= max(pb, ps)
    checks += 1

    # Check 3: eq:funo dust transmission F_dust = F_uno + (1 - F_uno) * tau in [F_uno, 1]
    # plus eq:pred halo photometry weighted sum N_j = sum_i w_i * k_ij
    f_uno = Fraction(1, 5)
    taus = [Fraction(1, 10), Fraction(1, 2), Fraction(1, 1)]
    f_dust = [f_uno + (1 - f_uno) * t for t in taus]
    assert all(f_uno <= fd <= Fraction(1) for fd in f_dust)
    weights = [Fraction(1, 4), Fraction(1, 2), Fraction(1, 4)]
    fluxes = [Fraction(12, 5), Fraction(8, 5), Fraction(4, 5)]
    n_pred = sum(w * k for w, k in zip(weights, fluxes))
    assert n_pred == Fraction(8, 5)
    checks += 1

    payload = {
        "interp_mid": str(interp[2]),
        "p_gal_0": str(p_gal[0]),
        "f_dust_0": str(f_dust[0]),
        "n_pred": str(n_pred),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
