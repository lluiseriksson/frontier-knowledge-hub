"""Pure-stdlib exact polynomial/rational verifier for 2612.08061:
Generalized Hermite-Birkhoff interpolation of arbitrary order via SWIMLS
(Fischer pairing adjointness, polyharmonic symbols & sharpened Komargodski-Levin threshold).
Zero floating point arithmetic.
"""

from fractions import Fraction
import hashlib
import math


def eval_diff_at_zero(sym, poly):
    """Exact Fischer inner product <q, p> = (q(D)p)(0) = sum_alpha alpha! q_alpha p_alpha."""
    total = Fraction(0)
    for alpha, q_coeff in sym.items():
        if alpha in poly:
            mult_fact = 1
            for a_i in alpha:
                mult_fact *= math.factorial(a_i)
            total += mult_fact * q_coeff * poly[alpha]
    return total


def poly_mul(p1, p2):
    out = {}
    for a1, c1 in p1.items():
        for a2, c2 in p2.items():
            key = tuple(a1[i] + a2[i] for i in range(len(a1)))
            out[key] = out.get(key, Fraction(0)) + c1 * c2
    return {k: v for k, v in out.items() if v != 0}


def poly_pow(p, power, dim):
    res = {tuple([0] * dim): Fraction(1)}
    for _ in range(power):
        res = poly_mul(res, p)
    return res


def apply_laplacian(poly, ell, dim):
    """Apply Delta^ell where Delta = sum_{j=0}^{dim-1} partial_j^2."""
    cur = dict(poly)
    for _ in range(ell):
        nxt = {}
        for alpha, coeff in cur.items():
            for j in range(dim):
                if alpha[j] >= 2:
                    factor = alpha[j] * (alpha[j] - 1)
                    new_a = list(alpha)
                    new_a[j] -= 2
                    key = tuple(new_a)
                    nxt[key] = nxt.get(key, Fraction(0)) + coeff * factor
        cur = {k: v for k, v in nxt.items() if v != 0}
    return cur


def min_even_strictly_greater(k):
    """Sharp SWIMLS condition alpha > k (with alpha even): k+2 if k even, k+1 if k odd."""
    return k + 2 if (k % 2 == 0) else k + 1


def main():
    checks = 0
    transcript = []

    # 1. Exact Fischer adjointness in 2D and 3D: <q, |z|^{2 ell} p> = <Delta^ell q, p> (`lem:fischer`)
    for dim in (2, 3):
        norm_sq = {}
        for j in range(dim):
            e2 = [0] * dim
            e2[j] = 2
            norm_sq[tuple(e2)] = Fraction(1)

        if dim == 2:
            q = {(4, 0): Fraction(2), (2, 2): Fraction(-3), (1, 3): Fraction(5), (0, 2): Fraction(1)}
            p = {(0, 0): Fraction(1), (1, 0): Fraction(2), (0, 2): Fraction(-1)}
        else:
            q = {(2, 2, 0): Fraction(3), (0, 0, 4): Fraction(1), (1, 2, 1): Fraction(4)}
            p = {(0, 0, 0): Fraction(2), (0, 1, 1): Fraction(-1)}

        for ell in (1, 2):
            weight = poly_pow(norm_sq, ell, dim)
            lhs = eval_diff_at_zero(q, poly_mul(weight, p))
            rhs = eval_diff_at_zero(apply_laplacian(q, ell, dim), p)
            assert lhs == rhs
            checks += 1
        transcript.append(("fischer_dim", dim))

    # 2. Exact monomial criterion (`lem:harmonic-monomial`):
    # Delta^ell(xi^beta) == 0 iff sum_j floor(beta_j / 2) < ell
    for ell in (1, 2, 3):
        for b0 in range(6):
            for b1 in range(6):
                beta = (b0, b1)
                lap = apply_laplacian({beta: Fraction(1)}, ell, 2)
                expected_zero = ((b0 // 2) + (b1 // 2) < ell)
                assert (len(lap) == 0) == expected_zero
                checks += 1

    # 3. Orthogonal polynomial decomposition (`rem:decomposition`) for 2D degree mu=4, ell=1:
    # dim(Pi_4 in 2D) = C(4+2, 2) = 15; dim(|z|^2 Pi_2) = C(2+2, 2) = 6 => dim(ker Delta|_{Pi_4}) = 9
    dim_pi4 = math.comb(4 + 2, 2)
    dim_pi2 = math.comb(2 + 2, 2)
    dim_ker = dim_pi4 - dim_pi2
    assert dim_pi4 == 15 and dim_pi2 == 6 and dim_ker == 9
    # Basis check: x^4 - 6 x^2 y^2 + y^4 is harmonic (Delta q = 0), hence orthogonal to |z|^2 Pi_2!
    harm_4 = {(4, 0): Fraction(1), (2, 2): Fraction(-6), (0, 4): Fraction(1)}
    assert len(apply_laplacian(harm_4, 1, 2)) == 0
    norm_sq_2d = {(2, 0): Fraction(1), (0, 2): Fraction(1)}
    for basis_m in [(0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2)]:
        assert eval_diff_at_zero(harm_4, poly_mul(norm_sq_2d, {basis_m: Fraction(1)})) == 0
        checks += 1
    transcript.append(("harm4", dim_ker))

    # 4. Sharpened Komargodski-Levin threshold (`cor:exact`): alpha > k (even alpha) vs K-L conjecture 2k
    for k in range(1, 10):
        alpha_sharp = min_even_strictly_greater(k)
        assert alpha_sharp % 2 == 0 and alpha_sharp > k
        if k >= 3:
            assert alpha_sharp < 2 * k  # strictly improves K-L 2k conjecture starting at k=3!
        checks += 1
    transcript.append(("kl_k4", min_even_strictly_greater(4), 2 * 4))

    payload = "|".join(str(x) for x in transcript)
    cert = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
