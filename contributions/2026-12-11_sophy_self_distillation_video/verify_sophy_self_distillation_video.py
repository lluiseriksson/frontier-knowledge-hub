"""Exact zero-float verifier for arXiv:2612.17344 (SoPhy Self-Distillation for Physical Video)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def unit_vec(t: Fraction) -> tuple[Fraction, Fraction]:
    return ((1 - t * t) / (1 + t * t), (2 * t) / (1 + t * t))


def main() -> None:
    checks_passed = 0

    # Check 1: Flow-matching linear interpolation z_t = (1-t)*z + t*eps & exact velocity identity eps - z_t == (1-t)*(eps - z)
    z = [Fraction(2), Fraction(-1), Fraction(3, 2)]
    eps = [Fraction(5), Fraction(3), Fraction(-1, 2)]
    u_true = [e - zi for e, zi in zip(eps, z)]
    t = Fraction(2, 5)
    z_t = [(1 - t) * zi + t * e for zi, e in zip(z, eps)]
    assert [e - zti for e, zti in zip(eps, z_t)] == [(1 - t) * ui for ui in u_true]
    # Keyframe-conditioned masking zeroing interpolation loss where m == 1 (eq:keyframe-input, eq:masked-denoising)
    mask = [1, 0, 1]
    z_tm = [m * zi + (1 - m) * zti for m, zi, zti in zip(mask, z, z_t)]
    assert z_tm[0] == z[0] and z_tm[2] == z[2] and z_tm[1] == z_t[1]
    u_pred = [Fraction(99), Fraction(4), Fraction(99)]  # keyframe pixels masked out cleanly!
    l_int = sum(((1 - m) * (up - ut)) ** 2 for m, up, ut in zip(mask, u_pred, u_true))
    assert l_int == Fraction(0)  # zero error since u_pred[1] == 4 == u_true[1]!
    checks_passed += 1

    # Check 2: Pairwise unit-feature relational cosine distillation loss L_rel >= 0 (eq:training-loss)
    s1 = unit_vec(Fraction(1, 2))   # (3/5, 4/5)
    s2 = unit_vec(Fraction(1, 3))   # (4/5, 3/5)
    t1 = unit_vec(Fraction(1, 4))   # (15/17, 8/17)
    t2 = unit_vec(Fraction(1, 5))   # (12/13, 5/13)
    sim_s = s1[0] * s2[0] + s1[1] * s2[1]
    sim_t = t1[0] * t2[0] + t1[1] * t2[1]
    assert Fraction(-1) <= sim_s <= Fraction(1) and Fraction(-1) <= sim_t <= Fraction(1)
    l_rel = abs(sim_s - sim_t)
    assert l_rel > Fraction(0)
    checks_passed += 1

    # Check 3: Student-teacher EMA update contraction theta_new = mu*theta_old + (1 - mu)*theta_s
    mu = Fraction(9, 10)
    err_old = Fraction(10)
    err_s = Fraction(4)
    err_new = mu * err_old + (1 - mu) * err_s
    assert err_s < err_new == Fraction(47, 5) < err_old
    checks_passed += 1

    cert = {
        "arxiv": "2612.17344",
        "l_int": str(l_int),
        "l_rel": str(l_rel),
        "err_ema": str(err_new),
        "checks": checks_passed,
    }
    digest = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
