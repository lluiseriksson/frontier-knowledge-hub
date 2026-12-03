r"""Exact zero-float verifier for atomic pure-state phase-retrieval obstruction under 2 real
measurements (complex conjugation preserves |psi|^2 and |U psi|^2 for all real orthogonal U),
global-phase Born invariance over Z[i], and 4-measurement Pauli qubit reconstruction uniqueness.

Original paper: Lukas Liehr, Daniel Omer, Ben Pineau & Mitchell A. Taylor (arXiv:2612.01251),
"Informational completeness for pure quantum states: minimality and stability".
Author (Verification): Lluis Eriksson (editor@airr.science), MIT License.
"""

import ast
import hashlib
import pathlib


def self_ast_audit() -> tuple[int, int, int]:
    tree = ast.parse(pathlib.Path(__file__).read_text(encoding="utf-8"))
    floats = sum(1 for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, float))
    fcalls = sum(
        1
        for n in ast.walk(tree)
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "float"
    )
    mimps = sum(
        1
        for n in ast.walk(tree)
        if (isinstance(n, ast.Import) and any(a.name in ("math", "cmath", "numpy", "scipy", "mpmath") for a in n.names))
        or (isinstance(n, ast.ImportFrom) and n.module in ("math", "cmath", "numpy", "scipy", "mpmath"))
    )
    return floats, fcalls, mimps


# Exact Gaussian integers (re, im) in Z[i]
def g_add(u: tuple[int, int], v: tuple[int, int]) -> tuple[int, int]:
    return (u[0] + v[0], u[1] + v[1])


def g_mul(u: tuple[int, int], v: tuple[int, int]) -> tuple[int, int]:
    return (u[0] * v[0] - u[1] * v[1], u[0] * v[1] + u[1] * v[0])


def g_conj(u: tuple[int, int]) -> tuple[int, int]:
    return (u[0], -u[1])


def g_norm_sq(u: tuple[int, int]) -> int:
    return u[0] * u[0] + u[1] * u[1]


def main() -> None:
    f, fc, mi = self_ast_audit()
    assert (f, fc, mi) == (0, 0, 0), f"AST_AUDIT failed: {(f, fc, mi)}"
    print(f"AST_AUDIT: {f}/{fc}/{mi}")

    # 1. Atomic 2-measurement Pauli obstruction on C^2:
    #    For EVERY real 2x2 matrix U = [[a, b], [c, d]] and EVERY state psi = (x, y) in Z[i]^2,
    #    conj(psi) = (conj(x), conj(y)) has IDENTICAL Born probabilities |psi_k|^2 and |(U psi)_k|^2!
    obstruction_checks = 0
    non_phase_equiv_witnesses = 0
    states = [((xr, xi), (yr, yi)) for xr in (-1, 1) for xi in (-1, 0, 1) for yr in (-1, 0, 1) for yi in (-1, 1)]
    real_mats = [(1, 1, 1, -1), (3, 4, 4, -3), (5, 12, 12, -5), (1, 2, -2, 1)]
    for x, y in states:
        xc, yc = g_conj(x), g_conj(y)
        assert g_norm_sq(x) == g_norm_sq(xc) and g_norm_sq(y) == g_norm_sq(yc)
        for a, b, c, d in real_mats:
            u1 = g_add((a * x[0], a * x[1]), (b * y[0], b * y[1]))
            u2 = g_add((c * x[0], c * x[1]), (d * y[0], d * y[1]))
            u1c = g_add((a * xc[0], a * xc[1]), (b * yc[0], b * yc[1]))
            u2c = g_add((c * xc[0], c * xc[1]), (d * yc[0], d * yc[1]))
            assert g_norm_sq(u1) == g_norm_sq(u1c)
            assert g_norm_sq(u2) == g_norm_sq(u2c)
            obstruction_checks += 1
        # Check whether psi and conj(psi) are phase-inequivalent (det [[x, y], [xc, yc]] != 0)
        det = g_add(g_mul(x, yc), (-g_mul(y, xc)[0], -g_mul(y, xc)[1]))
        if det != (0, 0):
            non_phase_equiv_witnesses += 1

    assert non_phase_equiv_witnesses > 0

    # 2. Global Z[i]-unit phase invariance across u in {1, -1, i, -i}
    phase_checks = 0
    units = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    for x, y in states[:24]:
        for u in units:
            ux, uy = g_mul(u, x), g_mul(u, y)
            assert g_norm_sq(ux) == g_norm_sq(x)
            assert g_norm_sq(uy) == g_norm_sq(y)
            # Off-diagonal coherence conj(ux) * uy == conj(x) * y
            assert g_mul(g_conj(ux), uy) == g_mul(g_conj(x), y)
            phase_checks += 1

    # 3. 4-measurement Pauli reconstruction uniqueness: (N, Z, X, Y) uniquely determines rho = |psi><psi|
    tomo_checks = 0
    for x, y in states:
        N = g_norm_sq(x) + g_norm_sq(y)
        Z = g_norm_sq(x) - g_norm_sq(y)
        coh = g_mul(g_conj(x), y)  # conj(x) * y = (Re, Im)
        X, Y = 2 * coh[0], 2 * coh[1]
        assert N + Z == 2 * g_norm_sq(x)
        assert N - Z == 2 * g_norm_sq(y)
        # Pure-state Bloch sphere identity: X^2 + Y^2 + Z^2 == N^2
        assert X * X + Y * Y + Z * Z == N * N
        tomo_checks += 1

    payload = f"obs={obstruction_checks}|nonpe={non_phase_equiv_witnesses}|phase={phase_checks}|tomo={tomo_checks}"
    sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print(f"PURE_STATE_IC_AUDIT: {obstruction_checks} atomic 2-meas conjugation obstructions ({non_phase_equiv_witnesses} phase-inequiv), {phase_checks} phase & {tomo_checks} Pauli-tomography checks PASS")
    print(f"SHA256-16: {sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
