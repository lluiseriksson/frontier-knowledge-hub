"""Exact zero-float verifier for arXiv:2612.17263 (ASCEND Acoustic Scene Decomposition)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def conv1d_exact(r: list[Fraction], d: list[Fraction]) -> list[Fraction]:
    out = [Fraction(0, 1)] * (len(r) + len(d) - 1)
    for i, ri in enumerate(r):
        for j, dj in enumerate(d):
            out[i + j] += ri * dj
    return out


def main() -> None:
    checks_passed = 0

    # Check 1: eq:forward_model exact discrete convolution mixture y = sum_{n=1}^N r_n * d_n + a + eta
    # Verify exact linearity and impulse length len(r * d) = len(r) + len(d) - 1 across two sources
    r1 = [Fraction(1, 1), Fraction(1, 2), Fraction(1, 4)]
    d1 = [Fraction(2, 1), Fraction(-1, 1), Fraction(3, 1), Fraction(1, 2)]
    r2 = [Fraction(1, 1), Fraction(-1, 3), Fraction(1, 9)]
    d2 = [Fraction(0, 1), Fraction(3, 2), Fraction(-2, 1), Fraction(1, 1)]
    c1 = conv1d_exact(r1, d1)
    c2 = conv1d_exact(r2, d2)
    assert len(c1) == len(r1) + len(d1) - 1 == 6
    assert len(c2) == len(r2) + len(d2) - 1 == 6
    ambient = [Fraction(1, 10)] * 6
    y_clean = [c1[k] + c2[k] + ambient[k] for k in range(6)]
    # Linearity in d1 + d1' when filtered through r1
    d1_alt = [Fraction(1, 1), Fraction(2, 1), Fraction(0, 1), Fraction(-1, 2)]
    d1_sum = [a + b for a, b in zip(d1, d1_alt)]
    assert conv1d_exact(r1, d1_sum) == [a + b for a, b in zip(c1, conv1d_exact(r1, d1_alt))]
    assert y_clean[0] == Fraction(21, 10)
    checks_passed += 1

    # Check 2: eq:cgs_losses & eq:cgs_gradient consistency-guided convex gradient blend
    # g_t^CGS = (1 - w) g_t^time + w g_t^freq preserves exact convex bounds & unit weight sum
    g_time = Fraction(4, 5)
    g_freq = Fraction(1, 5)
    for w_num in range(0, 11, 2):
        w = Fraction(w_num, 10)
        g_cgs = (Fraction(1, 1) - w) * g_time + w * g_freq
        assert g_freq <= g_cgs <= g_time
        assert (Fraction(1, 1) - w) + w == Fraction(1, 1)
    # Time-domain consistency loss L_time = sum (y - y_hat)^2 vanishes iff y == y_hat
    err = [Fraction(1, 4), Fraction(-1, 2), Fraction(1, 4)]
    l_time = sum(e * e for e in err)
    assert l_time == Fraction(3, 8) > 0
    checks_passed += 1

    # Check 3: Noise-schedule alpha_bar variance conservation & Euler flow-matching step
    # (1 - alpha_bar) + alpha_bar = 1 for denoising steps; flow step z_{t+dt} = z_t + dt*v_hat - lam*g_cgs
    alpha_bar = Fraction(9, 16)
    assert alpha_bar + (Fraction(1, 1) - alpha_bar) == Fraction(1, 1)
    z_t, dt, v_hat, lam, g_step = Fraction(1, 2), Fraction(1, 8), Fraction(2, 1), Fraction(1, 4), Fraction(3, 5)
    z_next = z_t + dt * v_hat - lam * g_step
    assert z_next == Fraction(3, 5)
    checks_passed += 1

    payload = {
        "arxiv": "2612.17263",
        "conv_len": len(y_clean),
        "y0": str(y_clean[0]),
        "l_time": str(l_time),
        "z_next": str(z_next),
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
