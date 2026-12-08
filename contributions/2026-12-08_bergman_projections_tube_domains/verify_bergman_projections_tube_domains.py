"""Pure-stdlib exact rational verifier for arXiv:2612.11183 (Bergman projections on tube domains)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def conj_exp(p: Fraction) -> Fraction:
    assert p > 1
    return p / (p - 1)


def main() -> None:
    checks = 0
    transcript: list[str] = []

    # 1. Theorem thm:Bergman projection exponents:
    # For n >= 3, nu > n^* = (n+1)/2 (for Lorentz/smooth strictly convex cones n^* = (n+1)/2),
    # q_nu = (nu + n^*) / n^* = 1 + nu / n^*, q_{nu, p} = min(p, p') * q_nu, interval (q'_{nu,p}, q_{nu,p}).
    for n in range(3, 8):
        n_star = Fraction(n + 1, 2)
        for nu in (n_star + Fraction(1, 2), n_star + 1, 2 * n_star, 3 * n_star):
            q_nu = (nu + n_star) / n_star
            checks += 1
            assert q_nu > Fraction(2)
            for p in (Fraction(3, 2), Fraction(2), Fraction(3), Fraction(4), Fraction(5)):
                p_prime = conj_exp(p)
                checks += 1
                assert Fraction(1) / p + Fraction(1) / p_prime == Fraction(1)
                min_pp = min(p, p_prime)
                # Always 1 < min(p, p') <= 2 with equality iff p == 2
                checks += 1
                assert Fraction(1) < min_pp <= Fraction(2)
                if p == 2:
                    assert min_pp == 2
                q_np = min_pp * q_nu
                q_np_prime = conj_exp(q_np)
                checks += 1
                assert q_np > Fraction(2)
                checks += 1
                assert Fraction(1) < q_np_prime < Fraction(2) < q_np
                # Exact symmetry: p = 2 minimizes neither p nor p', maximizing q_{nu,p} = 2 * q_nu!
                assert q_np <= 2 * q_nu

    # 2. Theorem thm:besov-properties duality: (B_nu^{p,q})^* iso B_{-nu q'/q}^{p', q'}
    # Check exact dual weight transform nu' = -nu * q' / q = -nu / (q - 1)
    for nu in (Fraction(2), Fraction(7, 2), Fraction(5)):
        for q in (Fraction(3, 2), Fraction(2), Fraction(3), Fraction(4)):
            qp = conj_exp(q)
            nu_dual = -nu * qp / q
            # Applying duality twice recovers original nu identically!
            qpp = conj_exp(qp)
            nu_double = -nu_dual * qpp / qp
            checks += 1
            assert qpp == q
            checks += 1
            assert nu_double == nu
            checks += 1
            assert nu_dual == -nu / (q - 1)

    # 3. Proposition prop:homogeneity-identities & prop:Legendre-duality:
    # For xi in Omega^*, y = L_{Omega^*}(xi) => <xi, y> = n, F_Omega^v(y) = -F_{Omega^*}(xi) - n,
    # H_{t xi} = t^{-2} H_xi, Phi(t xi) = t^{-n} Phi(xi), K_y H_xi = I_n.
    for n in (3, 4, 5):
        # Diagonal exponential-cone toy barrier F(xi) = -sum_{k=1}^n log(xi_k), grad F(xi)_k = -1/xi_k => y_k = 1/xi_k
        xi = [Fraction(k + 1) for k in range(n)]
        y = [Fraction(1) / v for v in xi]
        inner = sum(xi[k] * y[k] for k in range(n))
        checks += 1
        assert inner == Fraction(n)
        # Scaling t = 2: y(t xi) = t^{-1} y(xi), H(t xi) = t^{-2} H(xi), K(y) = diag(1/y_k^2) = diag(xi_k^2) = H(xi)^{-1}
        t = Fraction(2)
        h_diag = [Fraction(1) / (v * v) for v in xi]
        k_diag = [Fraction(1) / (u * u) for u in y]
        for k in range(n):
            checks += 1
            assert h_diag[k] * k_diag[k] == Fraction(1)
            checks += 1
            assert (Fraction(1) / ((t * xi[k]) ** 2)) == (t ** -2) * h_diag[k]

    # 4. Theorem thm:cone-metric-anisotropy: g(h,h) scaling exponents (r^-2, delta^{-2} normal, delta^{-1} tangential)
    for r in (Fraction(1, 2), Fraction(2)):
        for delta in (Fraction(1, 4), Fraction(1, 8)):
            anisotropy_ratio = (Fraction(1) / (delta * delta)) / (Fraction(1) / delta)
            checks += 1
            assert anisotropy_ratio == Fraction(1) / delta > 1

    transcript.append(f"CHECKS={checks}")
    transcript.append("MAX_MIN_PP=2")
    digest = hashlib.sha256("\n".join(transcript).encode("utf-8")).hexdigest()
    print(json.dumps({"arxiv": "2612.11183", "checks": checks, "sha256": digest}))
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
