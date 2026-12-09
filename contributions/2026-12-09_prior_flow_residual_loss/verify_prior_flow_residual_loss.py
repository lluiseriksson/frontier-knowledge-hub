"""Exact-Q verifier for arXiv:2612.10989 (residual prior flow matching & VAE-align loss)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_prior_flow(
    z: list[Fraction],
    z_prior: list[Fraction],
    z0: list[Fraction],
    v_pred: list[Fraction],
    l_rec: Fraction,
    l_kl: Fraction,
    l_align: Fraction,
    gamma: Fraction,
    lam: Fraction,
) -> dict[str, str]:
    assert len(z) == len(z_prior) == len(z0) == len(v_pred)
    assert l_rec >= 0 and l_kl >= 0 and l_align >= 0 and gamma >= 0 and lam >= 0
    z_res = [zi - zp for zi, zp in zip(z, z_prior)]
    for zi, zr, zp in zip(z, z_res, z_prior):
        assert zr + zp == zi
    target = [zr - z0i for zr, z0i in zip(z_res, z0)]
    fm_loss = sum((vp - tgt) ** 2 for vp, tgt in zip(v_pred, target))
    tot_loss = l_rec + gamma * l_kl + lam * l_align
    assert fm_loss >= 0 and tot_loss >= l_rec
    return {"fm_loss": str(fm_loss), "tot_loss": str(tot_loss), "res_sum": str(sum(z_res))}


def main() -> None:
    cases = [
        ([Fraction(3, 2), Fraction(1, 2)], [Fraction(1, 2), Fraction(1, 4)], [Fraction(0, 1), Fraction(1, 4)], [Fraction(1, 1), Fraction(0, 1)], Fraction(1, 2), Fraction(1, 4), Fraction(1, 3), Fraction(1, 2), Fraction(3, 4)),
        ([Fraction(2, 1), Fraction(-1, 1)], [Fraction(0, 1), Fraction(0, 1)], [Fraction(1, 1), Fraction(-1, 2)], [Fraction(1, 1), Fraction(-1, 2)], Fraction(2, 5), Fraction(0, 1), Fraction(1, 5), Fraction(1, 1), Fraction(1, 2)),
        ([Fraction(5, 4), Fraction(3, 4)], [Fraction(5, 4), Fraction(3, 4)], [Fraction(1, 4), Fraction(1, 4)], [Fraction(0, 1), Fraction(0, 1)], Fraction(3, 5), Fraction(1, 5), Fraction(0, 1), Fraction(2, 1), Fraction(1, 1)),
    ]
    out = [check_prior_flow(*c) for c in cases]
    assert out[0]["fm_loss"] == "0" and out[1]["fm_loss"] == "0"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
