"""Exact rational verifier for QAP cognac/candor B&B rules (arXiv:2612.09816)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def warm_start_z00(z00: Fraction, z0r: Fraction, zrr: Fraction) -> Fraction:
    """Child-node root dual entry Z^c_{00} = Z_{00} + 2*Z_{0r} + Z_{rr} (eq:warmz)."""
    return z00 + Fraction(2) * z0r + zrr


def warm_start_z0a(z0s: Fraction, zrs: Fraction) -> Fraction:
    """Child-node linear dual entry Z^c_{0a} = Z_{0,sigma(a)} + Z_{r,sigma(a)} (eq:warmz)."""
    return z0s + zrs


def giveup_upper_bound(bt: Fraction, d1: Fraction, gamma_gu: Fraction) -> Fraction:
    """Extrapolated optimistic DNN convergence bound b(t) + 5 * d_1 * gamma / (1 - gamma) (eq:giveup)."""
    return bt + Fraction(5) * d1 * gamma_gu / (Fraction(1) - gamma_gu)


def parallel_efficiency(cpu_time: Fraction, slots: int, wall_time: Fraction) -> Fraction:
    """Candor parallel execution efficiency eta = CPU_time / (slots * wall_time) (eq:eta)."""
    return cpu_time / (Fraction(slots) * wall_time)


def main() -> None:
    checks = 0

    # Check 1: Exact quadratic-form preservation of child dual warm start Z^c (eq:warmz)
    z00, z0r, z0s, zrr, zrs, zss = (
        Fraction(10), Fraction(-3), Fraction(4), Fraction(7), Fraction(-2), Fraction(5)
    )
    zc00 = warm_start_z00(z00, z0r, zrr)
    zc0a = warm_start_z0a(z0s, zrs)
    zcab = zss
    for x in (Fraction(0), Fraction(1), Fraction(1, 3), Fraction(3, 5)):
        parent_qf = (
            z00 + zrr + zss * x * x
            + Fraction(2) * (z0r + z0s * x + zrs * x)
        )
        child_qf = zc00 + Fraction(2) * zc0a * x + zcab * x * x
        assert parent_qf == child_qf
    assert zc00 == Fraction(11) and zc0a == Fraction(2)
    checks += 1

    # Check 2: Give-up pruning condition & cut-zone threshold (eq:giveup, eq:cutzone)
    tau = Fraction(100)
    bt = Fraction(91)
    d1 = Fraction(1)
    gamma_gu = Fraction(3, 5)  # 5 * 1 * (3/5) / (2/5) = 15/2 = 7.5 => 91 + 7.5 = 98.5 < 100
    gu = giveup_upper_bound(bt, d1, gamma_gu)
    assert gu == Fraction(197, 2) and gu < tau
    # Cross-multiplied denominator-cleared form (1 - gamma > 0)
    assert bt * (Fraction(1) - gamma_gu) + Fraction(5) * d1 * gamma_gu < tau * (Fraction(1) - gamma_gu)
    # Cut-zone check: tau - z_dnn <= zeta * max(1, |v|)
    z_dnn = Fraction(96)
    zeta = Fraction(1, 10)
    v_val = Fraction(-45)
    assert tau - z_dnn == Fraction(4) <= zeta * max(Fraction(1), abs(v_val))
    checks += 1

    # Check 3: Parallel candor efficiency & QPB dual valid inequality (eq:eta, eq:qpbdual)
    eta = parallel_efficiency(Fraction(950), 16, Fraction(64))
    assert eta == Fraction(950, 1024) == Fraction(475, 512)
    assert Fraction(0) < eta <= Fraction(1)
    # QPB dual certificate inequality: s + cost(X) >= z_QPB + <U, X>
    s_shift, cost_x, z_qpb, u_dot_x = Fraction(12), Fraction(88), Fraction(95), Fraction(3)
    assert s_shift + cost_x >= z_qpb + u_dot_x
    checks += 1

    payload = {
        "paper": "arXiv:2612.09816",
        "checks": checks,
        "zc00": str(zc00),
        "zc0a": str(zc0a),
        "giveup": str(gu),
        "eta": str(eta),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
