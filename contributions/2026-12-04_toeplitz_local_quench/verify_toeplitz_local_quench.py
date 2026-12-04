"""Exact zero-float Q[i] verifier for arXiv:2612.04961 (Toeplitz Local-Quench Dynamics)."""

from __future__ import annotations

import hashlib
import json
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent


class Qi:
    """Exact Gaussian rational a + b*i with Fraction coefficients."""

    __slots__ = ("re", "im")

    def __init__(self, re: Fraction | int = 0, im: Fraction | int = 0) -> None:
        self.re = re if isinstance(re, Fraction) else Fraction(re)
        self.im = im if isinstance(im, Fraction) else Fraction(im)

    def __add__(self, other: Qi) -> Qi:
        return Qi(self.re + other.re, self.im + other.im)

    def __sub__(self, other: Qi) -> Qi:
        return Qi(self.re - other.re, self.im - other.im)

    def __neg__(self) -> Qi:
        return Qi(-self.re, -self.im)

    def __mul__(self, other: Qi) -> Qi:
        return Qi(
            self.re * other.re - self.im * other.im,
            self.re * other.im + self.im * other.re,
        )

    def __truediv__(self, other: Qi) -> Qi:
        denom = other.re * other.re + other.im * other.im
        if denom == 0:
            raise ZeroDivisionError("Division by zero in Q[i]")
        return Qi(
            (self.re * other.re + self.im * other.im) / denom,
            (self.im * other.re - self.re * other.im) / denom,
        )

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Qi):
            return False
        return self.re == other.re and self.im == other.im

    def __repr__(self) -> str:
        return f"({self.re})+({self.im})i"


ZERO = Qi(0, 0)
ONE = Qi(1, 0)


def mat_eye(n: int) -> list[list[Qi]]:
    return [[ONE if i == j else ZERO for j in range(n)] for i in range(n)]


def mat_zero(r: int, c: int) -> list[list[Qi]]:
    return [[ZERO for _ in range(c)] for _ in range(r)]


def mat_mul(A: list[list[Qi]], B: list[list[Qi]]) -> list[list[Qi]]:
    r, inner, c = len(A), len(B), len(B[0])
    return [[sum((A[i][k] * B[k][j] for k in range(inner)), ZERO) for j in range(c)] for i in range(r)]


def mat_add(A: list[list[Qi]], B: list[list[Qi]], sgn: int = 1) -> list[list[Qi]]:
    return [
        [A[i][j] + B[i][j] if sgn == 1 else A[i][j] - B[i][j] for j in range(len(A[0]))]
        for i in range(len(A))
    ]


def mat_scale(c: Qi, A: list[list[Qi]]) -> list[list[Qi]]:
    return [[c * x for x in row] for row in A]


def mat_det(A: list[list[Qi]]) -> Qi:
    n = len(A)
    M = [[A[i][j] for j in range(n)] for i in range(n)]
    det = ONE
    for c in range(n):
        piv = None
        for r in range(c, n):
            if M[r][c] != ZERO:
                piv = r
                break
        if piv is None:
            return ZERO
        if piv != c:
            M[c], M[piv] = M[piv], M[c]
            det = -det
        pv = M[c][c]
        det = det * pv
        for r in range(c + 1, n):
            if M[r][c] != ZERO:
                fac = M[r][c] / pv
                for k in range(c, n):
                    M[r][k] = M[r][k] - fac * M[c][k]
    return det


def mat_inv(A: list[list[Qi]]) -> list[list[Qi]]:
    n = len(A)
    aug = [list(A[i]) + mat_eye(n)[i] for i in range(n)]
    for c in range(n):
        piv = next(r for r in range(c, n) if aug[r][c] != ZERO)
        aug[c], aug[piv] = aug[piv], aug[c]
        pv = aug[c][c]
        aug[c] = [x / pv for x in aug[c]]
        for r in range(n):
            if r != c and aug[r][c] != ZERO:
                fac = aug[r][c]
                aug[r] = [aug[r][j] - fac * aug[c][j] for j in range(2 * n)]
    return [row[n:] for row in aug]


def build_exact_local_quench_model(Ns: int, p: int, m: int):
    """Build exact Q[i] lattice/spectral model (N_s=4, p=2 active, m=6 slices)."""
    # Exact orthonormal rational mode columns for N_s=4 (Hadamard / 2)
    h = Fraction(1, 2)
    U = [
        [Qi(h, 0), Qi(h, 0), Qi(h, 0), Qi(h, 0)],
        [Qi(h, 0), Qi(-h, 0), Qi(h, 0), Qi(-h, 0)],
        [Qi(h, 0), Qi(h, 0), Qi(-h, 0), Qi(-h, 0)],
        [Qi(h, 0), Qi(-h, 0), Qi(-h, 0), Qi(h, 0)],
    ]
    eps = [Fraction(-2, 3), Fraction(-1, 5), Fraction(1, 3), Fraction(4, 5)]
    dt = Fraction(1, 4)
    # Rational thermal occupation fractions nu_lambda in (0, 1) and Cayley factors z_lambda = (1 - i*dt*eps)^(-1)
    nu = [Fraction(3, 4), Fraction(3, 5), Fraction(2, 5), Fraction(1, 5)]
    z_fac = [ONE / Qi(Fraction(1), -dt * e) for e in eps]

    # Exact block-Toeplitz G0 on full Ns*m space (time blocks (i, j) for 0 <= i, j < m)
    def g0_block(i: int, j: int) -> list[list[Qi]]:
        exp_pow = j - i + 1
        blk = mat_zero(Ns, Ns)
        for lam in range(Ns):
            wt = Fraction(1) - nu[lam] if i <= j else -nu[lam]
            # Use exact integer powers of Cayley propagator z_fac[lam]^(exp_pow)
            z = z_fac[lam]
            if exp_pow >= 0:
                zp = ONE
                for _ in range(exp_pow):
                    zp = zp * z
            else:
                zinv = ONE / z
                zp = ONE
                for _ in range(-exp_pow):
                    zp = zp * zinv
            coeff = Qi(wt, 0) * zp
            for r in range(Ns):
                for r2 in range(Ns):
                    blk[r][r2] = blk[r][r2] + coeff * U[r][lam] * U[r2][lam]
        return blk

    G0_full = mat_zero(Ns * m, Ns * m)
    for ti in range(m):
        for tj in range(m):
            blk = g0_block(ti, tj)
            for r in range(Ns):
                for c in range(Ns):
                    G0_full[ti * Ns + r][tj * Ns + c] = blk[r][c]

    # Time-diagonal local scattering kernel K_loc (p x p) supported on modes {0, ..., p-1}
    K_loc = [
        [Qi(Fraction(1, 3), Fraction(1, 7)), Qi(Fraction(-1, 5), Fraction(1, 9))],
        [Qi(Fraction(1, 8), Fraction(-1, 4)), Qi(Fraction(2, 5), Fraction(1, 6))],
    ]
    K_full = mat_zero(Ns * m, Ns * m)
    for ti in range(m):
        for r in range(p):
            for c in range(p):
                K_full[ti * Ns + r][ti * Ns + c] = K_loc[r][c]

    # Active-sector block Toeplitz kernel blocks A_diff for diff in -(m-1)..(m-1)
    # T_m[i, j] = delta_{i,j} I_p - K_loc * (G0_full_{loc})[i, j]
    A_blocks: dict[int, list[list[Qi]]] = {}
    for diff in range(-(m - 1), m):
        # diff = i - j => take any pair (i, j) with i - j = diff
        i_ex = max(0, diff)
        j_ex = i_ex - diff
        g_loc = [[g0_block(i_ex, j_ex)[r][c] for c in range(p)] for r in range(p)]
        prod = mat_mul(K_loc, g_loc)
        eye = mat_eye(p) if diff == 0 else mat_zero(p, p)
        A_blocks[diff] = mat_add(eye, prod, -1)

    return G0_full, K_full, K_loc, A_blocks, z_fac, U, nu


def verify_levinson_and_modespace() -> dict[str, object]:
    Ns, p, m = 4, 2, 6
    G0_full, K_full, _, A_blocks, z_fac, _, _ = build_exact_local_quench_model(Ns, p, m)

    # 1. Full space block-triangular reduction: det(I - K G0) == det(T_m)
    I_full = mat_eye(Ns * m)
    full_op = mat_add(I_full, mat_mul(K_full, G0_full), -1)
    det_full = mat_det(full_op)

    def build_Tm(s: int) -> list[list[Qi]]:
        Tm = mat_zero(s * p, s * p)
        for ti in range(s):
            for tj in range(s):
                blk = A_blocks[ti - tj]
                for r in range(p):
                    for c in range(p):
                        Tm[ti * p + r][tj * p + c] = blk[r][c]
        return Tm

    T_full = build_Tm(m)
    det_T_full = mat_det(T_full)
    assert det_full == det_T_full
    assert det_T_full != ZERO

    # Check exact block-Toeplitz bordering symmetry (eq:bordering) at every step
    direct_dets: list[Qi] = [mat_det(build_Tm(l)) for l in range(1, m + 1)]

    # 2. Exact Block Levinson recursion (forward f_s and backward b_s block-column vectors)
    A0_inv = mat_inv(A_blocks[0])
    f_vec: list[list[list[Qi]]] = [A0_inv]  # length s, each entry is p x p block
    b_vec: list[list[list[Qi]]] = [A0_inv]
    levinson_dets: list[Qi] = [mat_det(A_blocks[0])]
    assert levinson_dets[0] == direct_dets[0]

    # Mode-space generating functions evaluated at each Cayley node z_fac[lam]
    F_mode = [mat_scale(z_fac[lam], f_vec[0]) for lam in range(Ns)]
    E_mode = [mat_scale(z_fac[lam], b_vec[0]) for lam in range(Ns)]

    for s in range(1, m):
        # Forward residual eps_f = sum_{k=1}^s A_{s+1-k} (f_s)_k  (block row s+1 of T_{s+1} * [f_s; 0])
        eps_f = mat_zero(p, p)
        for k_idx in range(s):
            eps_f = mat_add(eps_f, mat_mul(A_blocks[s - k_idx], f_vec[k_idx]), 1)
        # Backward residual eps_b = sum_{k=1}^s A_{-k} (b_s)_k   (block row 1 of T_{s+1} * [0; b_s])
        eps_b = mat_zero(p, p)
        for k_idx in range(s):
            eps_b = mat_add(eps_b, mat_mul(A_blocks[-(k_idx + 1)], b_vec[k_idx]), 1)

        Ip = mat_eye(p)
        Delta_f_inv = mat_inv(mat_add(Ip, mat_mul(eps_b, eps_f), -1))
        Delta_b_inv = mat_inv(mat_add(Ip, mat_mul(eps_f, eps_b), -1))
        coeff_b_in_f = mat_mul(-ONE and mat_scale(Qi(-1, 0), eps_f), Delta_f_inv)
        coeff_f_in_b = mat_mul(mat_scale(Qi(-1, 0), eps_b), Delta_b_inv)

        new_f: list[list[list[Qi]]] = []
        new_b: list[list[list[Qi]]] = []
        for idx in range(s + 1):
            f_part = f_vec[idx] if idx < s else mat_zero(p, p)
            b_part = b_vec[idx - 1] if idx >= 1 else mat_zero(p, p)
            new_f.append(mat_add(mat_mul(f_part, Delta_f_inv), mat_mul(b_part, coeff_b_in_f), 1))
            new_b.append(mat_add(mat_mul(f_part, coeff_f_in_b), mat_mul(b_part, Delta_b_inv), 1))

        f_vec, b_vec = new_f, new_b

        # Verify T_{s+1} f_{s+1} = I_hat_1 and T_{s+1} b_{s+1} = I_hat_{s+1}
        T_next = build_Tm(s + 1)
        f_flat = [row for blk in f_vec for row in blk]
        b_flat = [row for blk in b_vec for row in blk]
        Tf = mat_mul(T_next, f_flat)
        Tb = mat_mul(T_next, b_flat)
        for blk_row in range(s + 1):
            got_f = Tf[blk_row * p : (blk_row + 1) * p]
            got_b = Tb[blk_row * p : (blk_row + 1) * p]
            exp_f = mat_eye(p) if blk_row == 0 else mat_zero(p, p)
            exp_b = mat_eye(p) if blk_row == s else mat_zero(p, p)
            assert got_f == exp_f
            assert got_b == exp_b

        # Schur complement determinant update D_{s+1} = D_s / det((b_{s+1})_{s+1})
        next_det = levinson_dets[-1] / mat_det(b_vec[-1])
        levinson_dets.append(next_det)
        assert next_det == direct_dets[s]

        # Exact Mode-Space generating-function update vs direct sum_{k=1}^{s+1} (f/b)_k * z^k
        for lam in range(Ns):
            z = z_fac[lam]
            F_upd = mat_add(
                mat_mul(F_mode[lam], Delta_f_inv),
                mat_mul(mat_scale(z, E_mode[lam]), coeff_b_in_f),
                1,
            )
            E_upd = mat_add(
                mat_mul(F_mode[lam], coeff_f_in_b),
                mat_mul(mat_scale(z, E_mode[lam]), Delta_b_inv),
                1,
            )
            F_direct = mat_zero(p, p)
            E_direct = mat_zero(p, p)
            zp = z
            for k_idx in range(s + 1):
                F_direct = mat_add(F_direct, mat_scale(zp, f_vec[k_idx]), 1)
                E_direct = mat_add(E_direct, mat_scale(zp, b_vec[k_idx]), 1)
                zp = zp * z
            assert F_upd == F_direct
            assert E_upd == E_direct
            F_mode[lam] = F_upd
            E_mode[lam] = E_upd

    return {
        "Ns": Ns,
        "p": p,
        "m": m,
        "full_space_dim": Ns * m,
        "reduced_toeplitz_dim": p * m,
        "all_principal_minors_matched": len(levinson_dets),
        "det_T_m_real": str(det_T_full.re),
        "det_T_m_imag": str(det_T_full.im),
        "mode_space_generating_fn_matches": Ns * (m - 1),
    }


def main() -> int:
    res = verify_levinson_and_modespace()
    payload = {
        "arxiv_id": "2612.04961",
        "title": "Fast Exact Local-Quench Dynamics via Toeplitz Principal Minors",
        "exact_verification": res,
        "overall": "ALL PASS",
    }
    raw = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    cert_sha = hashlib.sha256(raw).hexdigest()
    payload["cert_sha256"] = cert_sha
    cert_path = HERE / "cert_toeplitz_local_quench.json"
    cert_path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print(f"OVERALL: ALL PASS\nCERT_SHA256: {cert_sha}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
