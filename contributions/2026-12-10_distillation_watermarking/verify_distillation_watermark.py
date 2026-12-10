"""Exact zero-float verifier for arXiv:2612.09348 (Distillation-Resilient Watermarking)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks = 0

    # Check 1: eq:forward_noising and eq:regular_latent_estimation on exact Pythagorean schedule a^2 + b^2 = 1
    schedules = [(Fraction(3, 5), Fraction(4, 5)), (Fraction(5, 13), Fraction(12, 13))]
    z0 = [Fraction(1, 2), Fraction(-3, 4), Fraction(5, 8)]
    eps = [Fraction(-1, 3), Fraction(2, 5), Fraction(1, 4)]
    for a, b in schedules:
        assert a ** 2 + b ** 2 == Fraction(1)
        z_t = [a * zi + b * ei for zi, ei in zip(z0, eps)]
        z0_exact = [(zt - b * ei) / a for zt, ei in zip(z_t, eps)]
        assert z0_exact == z0
    checks += 1

    # Check 2: eq:regular_latent_alignment exact error proportionality identity
    # z0_hat_theta - z0_hat_vartheta == (b/a) * (eps_vartheta - eps_theta)
    eps_t = [Fraction(-1, 4), Fraction(1, 2), Fraction(3, 8)]
    eps_s = [Fraction(-1, 5), Fraction(2, 5), Fraction(1, 2)]
    a, b = schedules[0]
    z_t = [a * zi + b * ei for zi, ei in zip(z0, eps)]
    z0_t = [(zt - b * et) / a for zt, et in zip(z_t, eps_t)]
    z0_s = [(zt - b * es) / a for zt, es in zip(z_t, eps_s)]
    for x, y, et, es in zip(z0_t, z0_s, eps_t, eps_s):
        assert x - y == (b / a) * (es - et)
    align_loss = sum((x - y) ** 2 for x, y in zip(z0_t, z0_s))
    eps_loss = sum((es - et) ** 2 for et, es in zip(eps_t, eps_s))
    assert (a ** 2) * align_loss == (b ** 2) * eps_loss
    checks += 1

    # Check 3: Orthogonal signal/noise variance preservation ||a*z0 + b*eps||^2 == a^2||z0||^2 + b^2||eps||^2
    z0_orth = [Fraction(1), Fraction(0), Fraction(1), Fraction(0)]
    eps_orth = [Fraction(0), Fraction(2), Fraction(0), Fraction(-2)]
    assert sum(zi * ei for zi, ei in zip(z0_orth, eps_orth)) == Fraction(0)
    zt_orth = [a * zi + b * ei for zi, ei in zip(z0_orth, eps_orth)]
    assert sum(v ** 2 for v in zt_orth) == (a ** 2) * sum(zi ** 2 for zi in z0_orth) + (b ** 2) * sum(ei ** 2 for ei in eps_orth)
    checks += 1

    payload = {
        "align_loss": str(align_loss),
        "eps_loss": str(eps_loss),
        "orth_norm2": str(sum(v ** 2 for v in zt_orth)),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
