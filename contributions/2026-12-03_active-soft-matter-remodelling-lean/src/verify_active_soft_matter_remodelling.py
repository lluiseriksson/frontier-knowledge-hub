"""Exact-Q audit for arXiv:2612.04131 (Stefano Turzi):
Transient-network active soft matter with two remodelling channels:
isometric positive chemical power consumption & creep-vs-shortening transition."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Isometric condition: r1 + r2 = 0 => r1 = -r2 != 0
    # Total dissipation D = eta1*r1^2 + eta2*r2^2 = (eta1 + eta2)*r2^2 > 0
    eta1, eta2 = Fraction(3, 2), Fraction(5, 2)
    r2 = Fraction(4, 5)
    r1 = -r2
    assert r1 + r2 == 0
    diss = eta1 * r1**2 + eta2 * r2**2
    assert diss == (eta1 + eta2) * r2**2 == Fraction(64, 25) > 0
    checks.append(f"isometric_diss={diss}")

    # Force-controlled creep test: v = (sigma - f_act) / mu
    mu = Fraction(2)
    sigma = Fraction(5)
    # Delayed motor activation: f_act = 0 -> passive creep v = 5/2
    v_passive = (sigma - 0) / mu
    # Moderate motor: f_act = 3 < 5 -> reduced creep 0 < v = 1 < 5/2
    v_reduced = (sigma - 3) / mu
    # Stall: f_act = 5 -> v = 0
    v_stall = (sigma - 5) / mu
    # Strong motor: f_act = 8 > 5 -> active shortening v = -3/2 < 0
    v_shorten = (sigma - 8) / mu
    assert v_shorten < v_stall == 0 < v_reduced < v_passive
    checks.append(f"creep_regimes=({v_passive},{v_reduced},{v_stall},{v_shorten})")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("ACTIVE_SOFT_MATTER_REMODELLING:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
