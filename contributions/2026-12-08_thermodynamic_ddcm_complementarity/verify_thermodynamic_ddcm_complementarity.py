"""Exact zero-float verifier for arXiv:2612.11538 (Thermodynamic Admissibility in DDCM)."""

from fractions import Fraction
import hashlib
import json


def beta_part(psi: Fraction) -> Fraction:
    return psi if psi <= 0 else Fraction(0)


def nu_part(psi: Fraction) -> Fraction:
    return psi if psi >= 0 else Fraction(0)


def uzawa_update(nu_prev: Fraction, rho: Fraction, s_dot_e: Fraction) -> Fraction:
    cand = nu_prev + rho * s_dot_e
    return cand if cand >= 0 else Fraction(0)


def lin_prod(nu_k: Fraction, s_k: Fraction, nu_next: Fraction, s_next: Fraction) -> Fraction:
    return nu_k * s_next + nu_next * s_k - nu_k * s_k


def dot_vec(a: tuple[Fraction, ...], b: tuple[Fraction, ...]) -> Fraction:
    return sum((x * y for x, y in zip(a, b)), Fraction(0))


def main() -> int:
    checks = 0
    transcript: list[str] = []

    # 1. PDAS complementarity splitting beta + nu = psi, beta * nu = 0, and rho-invariance
    psi_samples = [
        Fraction(-5, 2), Fraction(-1), Fraction(-1, 7), Fraction(0),
        Fraction(1, 5), Fraction(1), Fraction(7, 3),
    ]
    for psi in psi_samples:
        b = beta_part(psi)
        n = nu_part(psi)
        assert b + n == psi
        assert b <= 0 and n >= 0
        assert b * n == 0
        # Inactive / Active consistency check with manufactured s . e = beta * |e|^2
        e_sq = Fraction(13, 4)
        s_dot_e = b * e_sq
        assert s_dot_e <= 0
        assert n * s_dot_e == 0
        for rho in (Fraction(1, 10), Fraction(1), Fraction(5, 2), Fraction(100)):
            nu_u = uzawa_update(n, rho, s_dot_e)
            assert nu_u == n  # exact fixed point at complementarity
            psi_pdas = n + rho * s_dot_e
            assert (psi_pdas > 0) == (n > 0)
            checks += 1
    transcript.append(f"pdas_split:{len(psi_samples)}")

    # 2. Newton linearization defect identity
    for nu_k in (Fraction(0), Fraction(2, 3), Fraction(5, 4)):
        for nu_n in (Fraction(1, 5), Fraction(4, 3)):
            for s_k in (Fraction(-3, 2), Fraction(1, 2)):
                for s_n in (Fraction(-1), Fraction(7, 4)):
                    defect = nu_n * s_n - lin_prod(nu_k, s_k, nu_n, s_n)
                    assert defect == (nu_n - nu_k) * (s_n - s_k)
                    checks += 1
    transcript.append("newton_defect:ok")

    # 3. Uniform ellipticity dissipation s . e <= -alpha ||e||^2 <= 0 in diffusion-reaction
    alpha = Fraction(3, 5)
    # Symmetrized SPD tensor D = [[1, 1/5], [1/5, 4/5]] has eigenvalues >= 3/5
    D = ((Fraction(1), Fraction(1, 5)), (Fraction(1, 5), Fraction(4, 5)))
    for e in ((Fraction(2), Fraction(-1)), (Fraction(1, 3), Fraction(3, 4)), (Fraction(-5, 2), Fraction(-2))):
        De = (D[0][0] * e[0] + D[0][1] * e[1], D[1][0] * e[0] + D[1][1] * e[1])
        s = (-De[0], -De[1])
        norm_sq = dot_vec(e, e)
        diss = dot_vec(s, e)
        assert diss <= -alpha * norm_sq
        assert diss <= 0
        checks += 1

    # 4. Bounded noise ratio box (eq:boundsnoiseddata)
    deltas = (Fraction(0), Fraction(1, 10), Fraction(1, 4), Fraction(2, 5))
    for delta in deltas:
        lo = (Fraction(1) - delta) / (Fraction(1) + delta)
        hi = (Fraction(1) + delta) / (Fraction(1) - delta)
        assert lo <= Fraction(1) <= hi
        assert lo * hi == Fraction(1)
        for step_s in (-1, 0, 1):
            for step_e in (-1, 0, 1):
                eta_s = delta * step_s
                eta_e = delta * step_e
                ratio = (Fraction(1) + eta_s) / (Fraction(1) + eta_e)
                assert lo <= ratio <= hi
                checks += 1

    # 5. Linear elasticity Lamé ellipticity & Hooke work contraction nonnegativity
    for d in (2, 3):
        mu = Fraction(3, 2)
        lam = Fraction(2)
        assert lam + Fraction(2, d) * mu > 0
        # Test symmetric 2D strain tensor (eps_xx, eps_yy, eps_xy)
        eps = (Fraction(1, 2), Fraction(-1, 3), Fraction(1, 4))
        tr = eps[0] + eps[1]
        sig = (
            2 * mu * eps[0] + lam * tr,
            2 * mu * eps[1] + lam * tr,
            2 * mu * eps[2],
        )
        contraction = sig[0] * eps[0] + sig[1] * eps[1] + 2 * sig[2] * eps[2]
        assert contraction >= 0
        checks += 1

    payload = json.dumps({"checks": checks, "transcript": transcript}, sort_keys=True)
    cert_sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
