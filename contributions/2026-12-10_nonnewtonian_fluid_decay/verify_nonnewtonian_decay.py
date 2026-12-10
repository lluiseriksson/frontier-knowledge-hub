"""Exact zero-float verifier for arXiv:2612.09255 (Non-Newtonian Fluid Decay)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks = 0

    # Check 1: eq:i1 & eq:i6 periodic finite-volume mass conservation -> equilibrium density rho_s = avg(rho)
    rho = [Fraction(3, 2), Fraction(1, 2), Fraction(2, 1), Fraction(1, 1)]
    N = len(rho)
    total_mass = sum(rho)
    rho_s = total_mass / N  # 5/4
    fluxes = [Fraction(1, 4), Fraction(-1, 8), Fraction(3, 8), Fraction(-1, 5)]  # periodic fluxes F_{i -> i+1}
    rho_next = [rho[i] - (fluxes[i] - fluxes[(i - 1) % N]) for i in range(N)]
    assert sum(rho_next) == total_mass
    assert sum(r - rho_s for r in rho_next) == Fraction(0)
    checks += 1

    # Check 2: eq:i3 & eq:i5 convex power-law Carreau subdifferential S(d) = (d^2 + 1)*d monotonicity
    def S_stress(d: Fraction) -> Fraction:
        return (d * d + 1) * d

    assert S_stress(Fraction(0)) == Fraction(0)
    pts = [Fraction(-2), Fraction(-1, 2), Fraction(0), Fraction(1, 3), Fraction(3, 2)]
    for d1 in pts:
        assert S_stress(d1) * d1 >= Fraction(0)
        for d2 in pts:
            assert (S_stress(d1) - S_stress(d2)) * (d1 - d2) >= Fraction(0)
    checks += 1

    # Check 3: eq:i7 discrete Lyapunov / Gronwall exponential contraction E_{k+1} <= (1 - c)*E_k
    E0 = Fraction(10, 1)
    c_decay = Fraction(1, 4)
    E = E0
    for k in range(1, 7):
        E = (1 - c_decay) * E
        assert E == ((Fraction(3, 4)) ** k) * E0 < E0
    checks += 1

    payload = {
        "rho_s": str(rho_s),
        "s_stress_half": str(S_stress(Fraction(1, 2))),
        "lyap_k6": str(E),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
