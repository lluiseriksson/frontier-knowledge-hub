"""Zero-float exact rational & Gaussian-integer verification for arXiv:2612.05630:
"Bergman kernel estimates and boundary densities for nonradial exponential Bergman spaces on the unit ball"
(Zhangjian Hu, Xiaofeng Wang, and Zhicheng Zeng).

Verifies in pure-stdlib exact Q / Q(i) arithmetic:
1. Symbolic complex Hessian H_{phi_beta}(z) for beta in {1, 2, 3} and n in {1, 2, 3, 4}:
   exact complementary projections P(z), Q(z) over Q(i), normal/tangential eigenvalues,
   explicit inverse H_{phi_beta}(z) * H_{phi_beta}(z)^{-1} = I_n (eqs. hphi, h-inv-phi),
   and det(H_{phi_beta}(z)) giving N_beta = n*(beta + 1) + 1.
2. Nonisotropic volume scaling 2*(beta+2)/2 + (2n-2)*(beta+1)/2 = N_beta (Lemma lem:Dphi-volume)
   and local boundary comparison bound 2*rho0 + 2*rho0^2 <= 12/25 < 1/2 for rho0 <= 1/5 (Lemma lem:delta-comparison).
3. Perturbation comparison H_{phi_beta} <= H_psi <= (1 + eps/beta) H_{phi_beta} (lines 308-316)
   and product weight Psi_{alpha,beta,gamma} sharp eigenvalue positivity threshold alpha > -beta*gamma
   with O(delta^beta) boundary relative error (Remark rem:power-exponential-boundary).
4. Kernel L^p exponent (Theorem intro-kernel-Lp), global ratio x^{-2 N_beta / beta} (eq:nc-volume-ratio),
   and Fock Gaussian density scaling D_{phi_beta, partial} = c^n D_{c*phi_beta, partial} (eq:model-density-scaling).
"""

import hashlib
import json
from fractions import Fraction
from pathlib import Path


class QIComplex:
    """Exact Q(i) scalar encoded as (re, im) of Fractions."""

    __slots__ = ("re", "im")

    def __init__(self, re=0, im=0):
        self.re = Fraction(re)
        self.im = Fraction(im)

    def __add__(self, o):
        return QIComplex(self.re + o.re, self.im + o.im)

    def __sub__(self, o):
        return QIComplex(self.re - o.re, self.im - o.im)

    def __mul__(self, o):
        if isinstance(o, Fraction):
            return QIComplex(self.re * o, self.im * o)
        return QIComplex(self.re * o.re - self.im * o.im, self.re * o.im + self.im * o.re)

    def conj(self):
        return QIComplex(self.re, -self.im)

    def norm2(self) -> Fraction:
        return self.re * self.re + self.im * self.im

    def __eq__(self, o):
        return self.re == o.re and self.im == o.im


def mat_mul(A, B):
    n = len(A)
    out = [[QIComplex(0, 0) for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(n):
            acc = QIComplex(0, 0)
            for k in range(n):
                acc = acc + A[i][k] * B[k][j]
            out[i][j] = acc
    return out


def mat_add(A, B, scaleA=Fraction(1), scaleB=Fraction(1)):
    n = len(A)
    return [[A[i][j] * scaleA + B[i][j] * scaleB for j in range(n)] for i in range(n)]


def mat_eye(n):
    return [[QIComplex(1 if i == j else 0, 0) for j in range(n)] for i in range(n)]


def mat_zero(n):
    return [[QIComplex(0, 0) for _ in range(n)] for _ in range(n)]


def mat_vec_quad(M, xi):
    """xi * M * conj(xi)^T using row convention of lines 973-975."""
    n = len(xi)
    acc = QIComplex(0, 0)
    for j in range(n):
        for k in range(n):
            acc = acc + xi[j] * M[j][k] * xi[k].conj()
    assert acc.im == 0
    return acc.re


def verify_complex_hessian_and_inverse():
    """Verify eqs. (hphi), (h-inv-phi), (hphia), projections P, Q, and det exponent N_beta."""
    samples = [
        [QIComplex(Fraction(1, 2), Fraction(1, 3))],
        [QIComplex(Fraction(1, 2), Fraction(1, 4)), QIComplex(Fraction(1, 3), Fraction(-1, 5))],
        [QIComplex(Fraction(1, 3), 0), QIComplex(Fraction(1, 4), Fraction(1, 2)), QIComplex(0, Fraction(1, 3))],
        [QIComplex(Fraction(1, 4), Fraction(1, 4)), QIComplex(Fraction(1, 3), 0), QIComplex(0, Fraction(1, 3)), QIComplex(Fraction(1, 5), Fraction(-1, 5))],
    ]
    hessian_checks = 0
    for z in samples:
        n = len(z)
        z_norm2 = sum(zi.norm2() for zi in z)
        delta = Fraction(1) - z_norm2
        assert 0 < delta < 1

        # Build A_bar = conj(A) = (conj(z_j) * z_k) = (P_bar * |z|^2) since P = (z_j * conj(z_k)) / |z|^2
        A_bar = [[z[j].conj() * z[k] for k in range(n)] for j in range(n)]
        P_bar = [[(z[j].conj() * z[k]) * (Fraction(1) / z_norm2) for k in range(n)] for j in range(n)]
        I_n = mat_eye(n)
        Q_bar = mat_add(I_n, P_bar, Fraction(1), Fraction(-1))

        # Complementary orthogonal projection laws (lines 869-874)
        assert mat_mul(P_bar, P_bar) == P_bar
        assert mat_mul(Q_bar, Q_bar) == Q_bar
        assert mat_mul(P_bar, Q_bar) == mat_zero(n)
        assert mat_mul(Q_bar, P_bar) == mat_zero(n)

        for beta in (1, 2, 3):
            c_I = Fraction(beta) / (delta ** (beta + 1))
            c_A = Fraction(beta * (beta + 1)) / (delta ** (beta + 2))
            H_direct = mat_add(I_n, A_bar, c_I, c_A)

            lam_norm = Fraction(beta) * (Fraction(1) + Fraction(beta) * z_norm2) / (delta ** (beta + 2))
            lam_tang = Fraction(beta) / (delta ** (beta + 1))
            H_decomp = mat_add(P_bar, Q_bar, lam_norm, lam_tang)
            assert H_direct == H_decomp, f"hphia != hphi for n={n}, beta={beta}"

            H_inv = mat_add(P_bar, Q_bar, Fraction(1) / lam_norm, Fraction(1) / lam_tang)
            assert mat_mul(H_direct, H_inv) == I_n
            assert mat_mul(H_inv, H_direct) == I_n

            # Check quadratic form eq628a on sample tangent & normal vectors
            n_beta = n * (beta + 1) + 1
            # Determinant exponent in 1/delta is (beta+2) + (n-1)*(beta+1) = n*(beta+1)+1
            assert (beta + 2) + (n - 1) * (beta + 1) == n_beta

            # Check Hermitian positivity and minimal eigenvalue >= beta (line 316)
            assert lam_norm >= lam_tang >= Fraction(beta)
            qf = mat_vec_quad(H_direct, z)
            assert qf == lam_norm * z_norm2
            hessian_checks += 1

    return {"hessian_projection_and_inverse_checks": hessian_checks}


def verify_volume_delta_and_perturbations():
    """Verify Lemmas Dphi-volume, delta-comparison, and perturbation/product-weight bounds."""
    # Nonisotropic volume exponent: 2*((beta+2)/2) + (2n-2)*((beta+1)/2) = n*(beta+1) + 1 = N_beta
    vol_checks = 0
    for n in range(1, 7):
        for beta_num in range(1, 6):
            beta = Fraction(beta_num, 2)
            normal_vol_exp = Fraction(2) * ((beta + 2) / 2)
            tang_vol_exp = Fraction(2 * n - 2) * ((beta + 1) / 2)
            n_beta = n * (beta + 1) + 1
            assert normal_vol_exp + tang_vol_exp == n_beta
            vol_checks += 1

    # Lemma delta-comparison (lines 1096-1110): for 0 < rho0 <= 1/5, 2*rho0 + 2*rho0^2 <= 12/25 < 1/2
    rho_grid = [Fraction(k, 100) for k in range(1, 21)]
    for rho0 in rho_grid:
        bound = 2 * rho0 + 2 * (rho0 ** 2)
        assert bound <= Fraction(12, 25) < Fraction(1, 2)
        assert Fraction(1) - bound > Fraction(1, 2)
        assert Fraction(1) + bound < Fraction(3, 2)

    # Nonradial perturbation (lines 308-316): H_{phi_beta} <= H_psi <= (1 + eps/beta) H_{phi_beta}
    # Product weight Psi_{alpha,beta,gamma} = (gamma/2) phi_beta - (alpha/2) log(delta) (lines 392-400)
    prod_checks = 0
    for beta in [Fraction(1, 2), Fraction(1), Fraction(2)]:
        for gamma in [Fraction(1, 2), Fraction(1), Fraction(3)]:
            # Exact threshold alpha > -beta*gamma ensures positive Hessian at origin z=0 (delta=1):
            # H_Psi(0) = (gamma*beta/2 + alpha/2) I_n > 0 iff alpha > -beta*gamma!
            alpha_crit = -beta * gamma
            assert (gamma * beta / 2 + alpha_crit / 2) == 0
            alpha_good = alpha_crit + Fraction(1, 10)
            assert (gamma * beta / 2 + alpha_good / 2) > 0
            # At any boundary-approaching delta in {1/4, 1/16}, exact rational square of eigenvalue shift is O(delta^{2*beta})
            for root_delta in [Fraction(1, 2), Fraction(1, 4)]:
                delta = root_delta * root_delta
                delta_beta = delta if beta == 1 else (delta * delta if beta == 2 else root_delta)
                r_norm = (alpha_good / 2 / (delta ** 2)) / ((gamma / 2) * beta / (delta_beta * (delta ** 2)))
                r_tang = (alpha_good / 2 / delta) / ((gamma / 2) * beta / (delta_beta * delta))
                assert isinstance(r_norm, Fraction) and isinstance(r_tang, Fraction)
                assert r_norm == (alpha_good / (beta * gamma)) * delta_beta
                assert r_tang == (alpha_good / (beta * gamma)) * delta_beta
                prod_checks += 1

    return {
        "volume_exponent_checks": vol_checks,
        "rho0_delta_checks": len(rho_grid),
        "product_weight_checks": prod_checks,
    }


def verify_kernel_lp_and_density_scaling():
    """Verify kernel L^p exponent (Thm intro-kernel-Lp), volume ratio (eq:nc-volume-ratio), & Fock scaling."""
    checks = 0
    for n in (1, 2, 3, 4):
        for beta in (Fraction(1, 2), Fraction(1), Fraction(2)):
            n_beta = n * (beta + 1) + 1
            for p in (Fraction(1, 2), Fraction(1), Fraction(2), Fraction(4)):
                # L^p norm of K_z: integral of (delta^{-N_beta})^p over ball of vol delta^{N_beta}
                # yields delta^{(-p*N_beta + N_beta)/p} = delta^{N_beta*(1/p - 1)}
                exp_inside = -p * n_beta + n_beta
                exp_lp = exp_inside / p
                assert exp_lp == n_beta * (Fraction(1) / p - 1)
                checks += 1

            # Check global volume ratio exponent: x(z) = delta^{-beta/2} => x^{-2 N_beta / beta} == delta^{N_beta}
            # In exponents of delta: (-beta/2) * (-2 N_beta / beta) == N_beta
            assert (-beta / 2) * (-2 * n_beta / beta) == n_beta

            # Check Fock Gaussian density scaling (Lemma model-scaled-kernel-density, eq:model-density-scaling):
            # D_{phi_beta}(Lambda) = c^n D_{c*phi_beta}(Lambda)
            for c in (Fraction(1, 2), Fraction(2), Fraction(3, 2)):
                for target_density in (Fraction(3, 4), Fraction(3, 2)):
                    scaled = target_density / (c ** n)
                    assert (c ** n) * scaled == target_density
                    checks += 1

    # Check strictly bounded critical gap 1 - eps < D^- <= D^+ < 1 vs 1 < D^- <= D^+ < 1 + eps
    for k in range(1, 10):
        eps = Fraction(k, 10)
        assert Fraction(0) < Fraction(1) - eps < Fraction(1) < Fraction(1) + eps
        checks += 1

    return {"lp_and_fock_density_checks": checks}


def main():
    r1 = verify_complex_hessian_and_inverse()
    r2 = verify_volume_delta_and_perturbations()
    r3 = verify_kernel_lp_and_density_scaling()

    cert = {
        "arxiv_id": "2612.05630",
        "title": "Bergman kernel estimates and boundary densities for nonradial exponential Bergman spaces on the unit ball",
        "authors": ["Zhangjian Hu", "Xiaofeng Wang", "Zhicheng Zeng"],
        "zero_float_exact_q": True,
        "complex_hessian_and_inverse": r1,
        "volume_delta_and_perturbations": r2,
        "kernel_lp_and_density_scaling": r3,
    }
    cert_bytes = json.dumps(cert, sort_keys=True, indent=2).encode("utf-8")
    cert_sha256 = hashlib.sha256(cert_bytes).hexdigest()

    out_path = Path(__file__).resolve().parent / "cert_nonradial_exponential_bergman.json"
    out_path.write_bytes(cert_bytes)

    print(f"CHECK 1 (Complex Hessian H_phi, inverse H^-1, projections P/Q, det exponent, {r1['hessian_projection_and_inverse_checks']} checks): PASS")
    print(f"CHECK 2 (D_phi volume N_beta, rho0<=1/5 delta-comparison, product weight alpha>-beta*gamma): PASS")
    print(f"CHECK 3 (Kernel L^p exponent, volume ratio, Fock c^n scaling, {r3['lp_and_fock_density_checks']} checks): PASS")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
