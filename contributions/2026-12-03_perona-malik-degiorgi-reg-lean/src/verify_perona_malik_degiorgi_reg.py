"""Exact-Q verifier for Perona-Malik inflection threshold |s|=1, flux max 1/2 & 4th-order energy (arXiv:2612.04136)."""
from fractions import Fraction
import hashlib

def pm_flux(s):
    return s / (1 + s * s)

def pm_flux_deriv(s):
    return (1 - s * s) / ((1 + s * s) ** 2)

def main():
    lines = []
    ok = True

    # 1. Exact Perona-Malik flux q(s) = s/(1+s^2) <= 1/2 with equality iff s = 1
    samples = [Fraction(0), Fraction(1, 3), Fraction(1, 2), Fraction(3, 4), Fraction(1), Fraction(4, 3), Fraction(2), Fraction(5)]
    flux_ok = all(pm_flux(s) <= Fraction(1, 2) for s in samples) and (pm_flux(Fraction(1)) == Fraction(1, 2))
    # Strict forward-parabolic (q'(s) > 0) for |s| < 1 and backward-parabolic (q'(s) < 0) for |s| > 1
    fwd_ok = all(pm_flux_deriv(s) > 0 for s in [Fraction(0), Fraction(1, 3), Fraction(1, 2), Fraction(3, 4)])
    bwd_ok = all(pm_flux_deriv(s) < 0 for s in [Fraction(4, 3), Fraction(2), Fraction(5)])
    inf_ok = (pm_flux_deriv(Fraction(1)) == 0)
    ok &= (flux_ok and fwd_ok and bwd_ok and inf_ok)
    lines.append(f"perona_malik_flux: max_half={flux_ok} fwd={fwd_ok} bwd={bwd_ok} inflection_at_1={inf_ok}")

    # 2. Fourth-order De Giorgi bi-Laplacian regularization energy E_4(u) = sum (u_{i+1} - 2 u_i + u_{i-1})^2 >= 0
    # Vanishes on affine ramp u_i = a*i + b, strictly positive on staircasing jump
    u_aff = [Fraction(3 * i + 2, 5) for i in range(6)]
    u_step = [Fraction(0), Fraction(0), Fraction(0), Fraction(1), Fraction(1), Fraction(1)]
    e4_aff = sum((u_aff[i + 1] - 2 * u_aff[i] + u_aff[i - 1]) ** 2 for i in range(1, 5))
    e4_step = sum((u_step[i + 1] - 2 * u_step[i] + u_step[i - 1]) ** 2 for i in range(1, 5))
    e4_ok = (e4_aff == 0 and e4_step == Fraction(2))
    ok &= e4_ok
    lines.append(f"biharmonic_reg_energy: affine={e4_aff} step={e4_step} ok={e4_ok}")

    # 3. Linearized dispersion relation lambda(k) = -q'(s)*k^2 - eps^2 * k^4
    # In unstable backward regime s = 2 (q'(2) = -3/25), fourth-order term stabilizes all modes k^2 > 3/(25*eps^2)
    s0 = Fraction(2)
    qp = pm_flux_deriv(s0)  # -3/25
    eps = Fraction(1, 5)    # eps^2 = 1/25 -> critical k_c^2 = 3 -> k=1 unstable, k>=2 stabilized!
    lam1 = -qp * 1 - (eps ** 2) * 1
    lam2 = -qp * 4 - (eps ** 2) * 16
    disp_ok = (qp == Fraction(-3, 25) and lam1 == Fraction(2, 25) > 0 and lam2 == Fraction(-4, 25) < 0)
    ok &= disp_ok
    lines.append(f"degiorgi_stabilization: qp={qp} lam(k=1)={lam1} lam(k=2)={lam2} ok={disp_ok}")

    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode()).hexdigest()[:16]
    print(payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL:", "ALL PASS" if ok else "FAIL")
    assert ok

if __name__ == "__main__":
    main()
