"""Exact zero-float verifier for arXiv:2612.09217 (Instance-Sensitive CQs)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks = 0

    # Check 1: eqn:hexagon:issubw submodular width max{3/2 + rho/6, 5/4 + rho/2, 1 + 2*rho/3}
    def hex_subw(rho: Fraction) -> Fraction:
        return max(Fraction(3, 2) + rho / 6, Fraction(5, 4) + rho / 2, Fraction(1) + 2 * rho / 3)

    # At rho = 0: 3/2 == 1.5; at rho = 1: 7/4; at rho = 3/2: branch 2 == branch 3 == 2
    assert hex_subw(Fraction(0)) == Fraction(3, 2)
    assert hex_subw(Fraction(1)) == Fraction(7, 4)
    assert hex_subw(Fraction(3, 2)) == Fraction(2, 1)
    assert Fraction(5, 4) + Fraction(3, 2) / 2 == Fraction(1) + 2 * Fraction(3, 2) / 3 == Fraction(2)
    checks += 1

    # Check 2: eqn:fat-triangle:issubw submodular width max{3/2 + rho/3, 1 + 2*rho/3}
    def fat_tri(rho: Fraction) -> Fraction:
        return max(Fraction(3, 2) + rho / 3, Fraction(1) + 2 * rho / 3)

    assert fat_tri(Fraction(3, 2)) == Fraction(2, 1)
    for rho in [Fraction(0), Fraction(1, 2), Fraction(1)]:
        assert Fraction(3, 2) + rho / 3 > Fraction(1) + 2 * rho / 3
    for rho in [Fraction(2), Fraction(3), Fraction(5)]:
        assert Fraction(1) + 2 * rho / 3 > Fraction(3, 2) + rho / 3
    checks += 1

    # Check 3: eqn:acyclic:issubw acyclic bound 1 + ((k - 1)/k)*rho vs eqn:one:next linear entropy check
    for k in range(1, 6):
        for rho in [Fraction(0), Fraction(1, 2), Fraction(1), Fraction(3)]:
            ub = Fraction(1) + Fraction(k - 1, k) * rho
            assert ub <= Fraction(1) + rho
            if k == 1:
                assert ub == Fraction(1)
    # Check eqn:one:next (3/2 + rho/6) from (1/2)*(R_b + R_d + R_f) + (1/6)*E with R_i=1, E=rho
    assert Fraction(1, 2) * 3 + Fraction(1, 6) * Fraction(3) == Fraction(2)
    checks += 1

    payload = {
        "hex_rho1": str(hex_subw(Fraction(1))),
        "fat_tri_rho1": str(fat_tri(Fraction(1))),
        "acyclic_k3_rho2": str(Fraction(1) + Fraction(2, 3) * Fraction(2)),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
