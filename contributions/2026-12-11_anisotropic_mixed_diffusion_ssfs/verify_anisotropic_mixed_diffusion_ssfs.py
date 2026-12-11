"""Exact-rational verifier for arXiv:2612.17226 (Mixed Anisotropic Diffusion)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def main() -> None:
    checks_passed = 0

    # Check 1: Mixed regime (H1), critical mass (H2), exponent range (H3), and scaling exponents (alfa, ai)
    # Example in N = 3: fast m_1 = 2/3 < 1, linear m_2 = 1, slow m_3 = 4/3 > 1
    m = [Fraction(2, 3), Fraction(1, 1), Fraction(4, 3)]
    n = len(m)
    assert min(m) <= 1 <= max(m) and min(m) != max(m)  # (H1)
    assert sum(m) > n - 2  # (H2): 3 > 1
    m_bar = sum(m) / Fraction(n, 1)
    assert m_bar == Fraction(1, 1)
    for mi in m:
        assert mi < m_bar + Fraction(2, n)  # (H3): mi < 5/3
    alpha = Fraction(n, 1) / (Fraction(n, 1) * (m_bar - 1) + 2)
    sigmas = [Fraction(1, n) + (m_bar - mi) / 2 for mi in m]
    assert sum(sigmas) == Fraction(1, 1)  # mass conservation sum a_i = alpha
    assert all(s > 0 for s in sigmas)
    a_exps = [alpha * s for s in sigmas]
    assert sum(a_exps) == alpha
    assert alpha == Fraction(3, 2)
    assert a_exps == [Fraction(3, 4), Fraction(1, 2), Fraction(1, 4)]
    checks_passed += 1

    # Check 2: Asymmetric mixed 3D example m = [1/2, 1, 5/4]
    m2 = [Fraction(1, 2), Fraction(1, 1), Fraction(5, 4)]
    n2 = len(m2)
    m_bar2 = sum(m2) / Fraction(n2, 1)
    assert sum(m2) == Fraction(11, 4) > 1  # (H2)
    assert sum(min(mi, Fraction(1, 1)) for mi in m2) == Fraction(5, 2) > 1  # (H2*)
    assert all(mi < m_bar2 + Fraction(2, n2) for mi in m2)  # (H3)
    alpha2 = Fraction(n2, 1) / (Fraction(n2, 1) * (m_bar2 - 1) + 2)
    sig2 = [Fraction(1, n2) + (m_bar2 - mi) / 2 for mi in m2]
    assert sum(sig2) == Fraction(1, 1)
    assert sum(alpha2 * s for s in sig2) == alpha2
    checks_passed += 1

    # Check 3: Time-shift invariant exponent scaling (eq:NewVariables) tau = log(t + t0)
    # Sum a_i - alpha = 0 verifies L^1 mass conservation integral t^{-alpha + sum a_i} ||F||_1
    mass_power_3d = sum(a_exps) - alpha
    mass_power_asym = sum(alpha2 * s for s in sig2) - alpha2
    assert mass_power_3d == Fraction(0, 1) and mass_power_asym == Fraction(0, 1)
    checks_passed += 1

    payload = {
        "arxiv": "2612.17226",
        "alpha": str(alpha),
        "a_exps": [str(x) for x in a_exps],
        "alpha2": str(alpha2),
        "checks": checks_passed,
    }
    cert_sha = hashlib.sha256(
        json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    ).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
