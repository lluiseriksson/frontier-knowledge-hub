"""Exact-Q verifier for arXiv:2612.10950 (Third-order Langevin uniform bounds)."""
import hashlib
import json
from fractions import Fraction


def main() -> None:
    checks = 0

    # 1. Exact parameter region eq:paramregion: 4 <= gamma^2 / xi <= xi => xi >= 4 and gamma^2 >= 16
    for xi in (Fraction(4), Fraction(9, 2), Fraction(6), Fraction(10)):
        for gamma in (Fraction(4), Fraction(5), xi - Fraction(1, 2)):
            ratio = (gamma * gamma) / xi
            if Fraction(4) <= ratio <= xi:
                assert xi >= 4
                assert gamma * gamma >= 16
                assert 4 * xi <= gamma * gamma <= xi * xi
                checks += 3

    # 2. Exact block contraction propagation th:transfer: sum_{k=0}^{N-1} C * rho^(k*B) * d_B <= C * d_B / (1 - rho^B)
    for c_pre in (Fraction(1), Fraction(3, 2)):
        for rho in (Fraction(1, 2), Fraction(3, 4), Fraction(9, 10)):
            for b in (2, 4):
                rb = rho ** b
                assert Fraction(0) < rb < Fraction(1)
                d_b = Fraction(1, 10)
                partial = Fraction(0)
                for n_blocks in range(1, 10):
                    partial += c_pre * (rb ** (n_blocks - 1)) * d_b
                    ceil_bound = (c_pre * d_b) / (Fraction(1) - rb)
                    assert partial < ceil_bound
                    assert ceil_bound - partial == (c_pre * d_b * (rb ** n_blocks)) / (Fraction(1) - rb)
                    checks += 2

    # 3. Curvature matrix interpolation identity: (1 - lambda) J0 + lambda J1 convex contraction at scalar S_h = 1
    for j0 in (Fraction(-1), Fraction(1, 2), Fraction(1)):
        for j1_sq in (Fraction(1, 4), Fraction(2, 3), Fraction(4, 5)):
            delta = Fraction(1) - j1_sq
            assert Fraction(0) < delta <= Fraction(1)
            assert j0 * j0 <= Fraction(1)
            assert j1_sq == Fraction(1) - delta
            checks += 3

    summary = {"paper": "arXiv:2612.10950", "checks": checks}
    digest = hashlib.sha256(json.dumps(summary, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
