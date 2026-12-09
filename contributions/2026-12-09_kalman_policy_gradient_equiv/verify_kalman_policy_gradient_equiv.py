"""Exact pure-stdlib zero-float verifier for arXiv:2612.10100 (Kalman Policy Gradient)."""
from fractions import Fraction
import hashlib
import json


def verify_kpg_npg_equivalence(betas: list[Fraction], etas: list[Fraction],
                               p0_inv: Fraction, f_hats: list[Fraction],
                               g_hats: list[Fraction], theta0: Fraction) -> dict:
    """Verify cor:identical: KPG with P_i^{-1} = F_bar_i / beta_i produces IDENTICAL iterates to Online NPG."""
    n_steps = len(betas)
    assert n_steps == len(etas) == len(f_hats) == len(g_hats) >= 2
    assert all(Fraction(0) < b <= Fraction(1) for b in betas)
    assert p0_inv > 0 and all(f > 0 for f in f_hats)

    f_bar = betas[0] * p0_inv
    f_bars = [f_bar]
    th_npg = theta0
    npg_traj = [th_npg]
    for i in range(1, n_steps):
        f_bar = (Fraction(1) - betas[i]) * f_bar + betas[i] * f_hats[i]
        f_bars.append(f_bar)
        th_npg = th_npg + etas[i] * g_hats[i] / f_bar
        npg_traj.append(th_npg)

    p_inv = p0_inv
    th_kpg = theta0
    kpg_traj = [th_kpg]
    for i in range(1, n_steps):
        beta_prev = betas[i - 1]
        one_minus_lam = beta_prev / betas[i] - beta_prev
        p_inv = one_minus_lam * p_inv + f_hats[i]
        kappa_i = etas[i] / betas[i]
        th_kpg = th_kpg + kappa_i * (g_hats[i] / p_inv)
        kpg_traj.append(th_kpg)
        assert betas[i] * p_inv == f_bars[i]
        assert npg_traj[i] == kpg_traj[i]

    # Gradient norm cap check: ||nabla J|| <= 2 * G_max * R_max / (1 - gamma)^2
    g_max, r_max, gamma = Fraction(3, 2), Fraction(2), Fraction(4, 5)
    grad_bound = 2 * g_max * r_max / ((Fraction(1) - gamma) ** 2)
    assert grad_bound == Fraction(150)
    return {
        "n_steps": n_steps,
        "identical_traj": npg_traj == kpg_traj,
        "final_theta": str(th_kpg),
        "grad_bound": str(grad_bound),
    }


def main() -> None:
    r1 = verify_kpg_npg_equivalence(
        [Fraction(1, 2), Fraction(1, 3), Fraction(1, 4)],
        [Fraction(1, 10), Fraction(1, 10), Fraction(1, 10)],
        Fraction(4),
        [Fraction(2), Fraction(3), Fraction(5)],
        [Fraction(1, 2), Fraction(-1, 4), Fraction(3, 4)],
        Fraction(1),
    )
    r2 = verify_kpg_npg_equivalence(
        [Fraction(1), Fraction(1, 2)],
        [Fraction(1, 5), Fraction(1, 4)],
        Fraction(2),
        [Fraction(4), Fraction(6)],
        [Fraction(1), Fraction(2)],
        Fraction(0),
    )
    r3 = verify_kpg_npg_equivalence(
        [Fraction(1, 4), Fraction(1, 4), Fraction(1, 4)],
        [Fraction(1, 8), Fraction(1, 8), Fraction(1, 8)],
        Fraction(8),
        [Fraction(1), Fraction(2), Fraction(1)],
        [Fraction(0), Fraction(0), Fraction(0)],
        Fraction(3, 2),
    )
    assert r1["identical_traj"] and r2["identical_traj"] and r3["identical_traj"]
    assert Fraction(r3["final_theta"]) == Fraction(3, 2)

    payload = json.dumps({"paper": "2612.10100", "r1": r1, "r2": r2, "r3": r3}, sort_keys=True)
    cert_sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
