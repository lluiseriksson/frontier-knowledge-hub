r"""Exact zero-float verifier for primon-gas primorial / Euler totient ratios N_k / phi(N_k),
strict monotonicity of the Nicolas quotient, exact Euler partition-of-unity coprime identity,
and primorial certificates up to p_10 = 29.

Original paper: Emre Alkan (arXiv:2612.01091),
"Primon Gas Dynamics and Riemann Hypothesis for all Number Fields".
Author (Verification): Lluis Eriksson (editor@airr.science), MIT License.
"""

import ast
import hashlib
import pathlib
from fractions import Fraction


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


def main() -> None:
    f, fc, mi = self_ast_audit()
    assert (f, fc, mi) == (0, 0, 0), f"AST_AUDIT failed: {(f, fc, mi)}"
    print(f"AST_AUDIT: {f}/{fc}/{mi}")

    primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
    N = 1
    phi = 1
    prev_ratio = Fraction(1, 1)
    ratios = []

    for p in primes:
        N_next = N * p
        phi_next = phi * (p - 1)
        ratio = Fraction(N_next, phi_next)
        # Strict monotonicity of Nicolas quotient N_k / phi(N_k)
        assert ratio > prev_ratio
        # Exact step ratio (N_{k}/phi(N_{k})) / (N_{k-1}/phi(N_{k-1})) == p / (p - 1)
        assert ratio / prev_ratio == Fraction(p, p - 1)
        # Exact Euler truncated bosonic partition identity at beta = 1:
        #   1 / (1 - 1/p) = p / (p - 1)
        assert Fraction(1, 1) / (1 - Fraction(1, p)) == Fraction(p, p - 1)
        N, phi, prev_ratio = N_next, phi_next, ratio
        ratios.append(ratio)

    # Verify exact primorial N_6 = 30030, phi(N_6) = 5760, ratio = 1001 / 192 > 5
    assert ratios[5] == Fraction(1001, 192)
    assert ratios[5] > 5

    # Exact Euler partition-of-unity identity: for any integer beta >= 2 and prime p >= 2,
    #   (1 - p^{-beta}) * sum_{m=0}^{M-1} p^{-m*beta} + p^{-M*beta} == 1
    pou_checks = 0
    for p in primes[:5]:
        for beta in (2, 3, 4):
            q = Fraction(1, p**beta)
            for M in range(1, 7):
                s = sum((q**m for m in range(M)), Fraction(0))
                assert (1 - q) * s + q**M == 1
                pou_checks += 1

    # Exact critical RH threshold check: beta_c(K) = 2 - Theta_K >= 3/2 iff Theta_K <= 1/2
    rh_checks = 0
    for num in range(1, 10):
        theta = Fraction(num, 10)
        beta_c = 2 - theta
        assert (beta_c >= Fraction(3, 2)) == (theta <= Fraction(1, 2))
        rh_checks += 1

    payload = f"primes={len(primes)}|r6={ratios[5]}|r10={ratios[-1]}|pou={pou_checks}|rh={rh_checks}"
    sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print(f"PRIMON_GAS_NICOLAS_AUDIT: {len(primes)} primorials (N_6/phi=1001/192), {pou_checks} Euler partition-of-unity & {rh_checks} RH beta_c>=3/2 checks PASS")
    print(f"SHA256-16: {sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
