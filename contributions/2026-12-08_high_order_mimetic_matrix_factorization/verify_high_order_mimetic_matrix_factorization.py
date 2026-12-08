"""Pure-stdlib exact rational/integer verifier for 2612.08039:
High-order structure-preserving mimetic difference matrix factorization (Wang & Xu).
Zero floating point arithmetic.
"""

from fractions import Fraction
import hashlib


def periodic_circulant(row_map, n):
    """Build n x n periodic banded matrix with M[k, (k + offset) % n] = weight."""
    mat = [[Fraction(0) for _ in range(n)] for _ in range(n)]
    for k in range(n):
        for off, val in row_map.items():
            mat[k][(k + off) % n] += val
    return mat


def mat_mul(a, b):
    n = len(a)
    return [
        [sum(a[i][k] * b[k][j] for k in range(n)) for j in range(n)]
        for i in range(n)
    ]


def mat_transpose(a):
    n = len(a)
    return [[a[j][i] for j in range(n)] for i in range(n)]


def apply_1d_stencil(coeffs_dict, fn_eval):
    """Evaluate sum_s coeffs_dict[s] * fn_eval(s)."""
    total = Fraction(0)
    for shift, w in coeffs_dict.items():
        total += w * fn_eval(shift)
    return total


def main():
    checks = 0
    transcript = []

    # 1. Exact 4th-order staggered mimetic gradient G_4 (`eq.DefOfMDOperator` lines 186-189, h=1):
    # Centered half-integer stencil shifts s in {-3/2, -1/2, +1/2, +3/2} (stored as 2*s in {-3, -1, 1, 3})
    # Exact weights for sum w_s * (s)^ell = delta_{ell,1}, ell = 0,1,2,3:
    # w_{+1/2} = +27/24 = 9/8, w_{-1/2} = -27/24 = -9/8, w_{+3/2} = -1/24, w_{-3/2} = +1/24
    g4_weights = {-3: Fraction(1, 24), -1: Fraction(-27, 24), 1: Fraction(27, 24), 3: Fraction(-1, 24)}
    for ell in range(4):
        # Compute moment sum w * (two_s / 2)^ell exactly via Fraction(two_s, 2)^ell
        val = Fraction(0)
        for two_s, w in g4_weights.items():
            val += w * (Fraction(two_s, 2) ** ell)
        expected = Fraction(1) if ell == 1 else Fraction(0)
        assert val == expected
        checks += 1

    # Antisymmetry alpha_k = -alpha_{-k+1} and zero-sum cancellation (`thm.decomp.G` line 1063)
    assert g4_weights[-3] == -g4_weights[3] and g4_weights[-1] == -g4_weights[1]
    assert sum(g4_weights.values()) == 0
    checks += 2

    # 2. Exact 4th-order matrix factorization Theorem `thm.decomp.G`: G_4 = L * G_2 = G_2 * R, D_4 = R * D_2 = D_2 * L!
    # Wait: index convention: (G_2)_{j+1/2}^k: node k takes (-1 at cell k-1/2 -> index k-1, +1 at cell k+1/2 -> index k)
    # Using row_map offset from node k to cell c: cell k-1/2 is c=k-1 (weight -1), cell k+1/2 is c=k (weight +1)
    # Wait for L_{k, l}: symmetric Toeplitz m_0 = 26/24 = 13/12, m_1 = m_{-1} = -1/24!
    # Check (L G_2)[k, c]: node k receives L[k,k]*G_2[k,c] + L[k,k-1]*G_2[k-1,c] + L[k,k+1]*G_2[k+1,c]:
    # c = k-1 (i.e. x_{k-1/2}): L[k,k]*(-1) + L[k,k-1]*(+1) = -26/24 - 1/24 = -27/24! Exact match to g4_weights[-1]!
    # c = k (i.e. x_{k+1/2}): L[k,k]*(+1) + L[k,k+1]*(-1) = 26/24 - (-1/24) = +27/24! Exact match to g4_weights[+1]!
    # c = k-2 (i.e. x_{k-3/2}): L[k,k-1]*(-1) = +1/24! Exact match to g4_weights[-3]!
    # c = k+1 (i.e. x_{k+3/2}): L[k,k+1]*(+1) = -1/24! Exact match to g4_weights[+3]!
    for n_grid in (8, 12, 16):
        g2 = periodic_circulant({-1: Fraction(-1), 0: Fraction(1)}, n_grid)
        d2 = periodic_circulant({0: Fraction(-1), 1: Fraction(1)}, n_grid)  # D_2: cell j maps node j (-1), node j+1 (+1)
        g4 = periodic_circulant({-2: Fraction(1, 24), -1: Fraction(-27, 24), 0: Fraction(27, 24), 1: Fraction(-1, 24)}, n_grid)
        d4 = periodic_circulant({-1: Fraction(1, 24), 0: Fraction(-27, 24), 1: Fraction(27, 24), 2: Fraction(-1, 24)}, n_grid)

        l_op = periodic_circulant({-1: Fraction(-1, 24), 0: Fraction(26, 24), 1: Fraction(-1, 24)}, n_grid)
        r_op = periodic_circulant({-1: Fraction(-1, 24), 0: Fraction(26, 24), 1: Fraction(-1, 24)}, n_grid)

        # Symmetry L^T = L, R^T = R
        assert mat_transpose(l_op) == l_op
        assert mat_transpose(r_op) == r_op
        # Exact decompositions G_4 = L G_2 = G_2 R and D_4 = R D_2 = D_2 L!
        assert mat_mul(l_op, g2) == g4
        assert mat_mul(g2, r_op) == g4
        assert mat_mul(r_op, d2) == d4
        assert mat_mul(d2, l_op) == d4
        # Dual skew-adjointness G_4 = -D_4^T
        neg_d4_t = [[-val for val in row] for row in mat_transpose(d4)]
        assert g4 == neg_d4_t
        checks += 6

    # 3. Gershgorin strict diagonal dominance of L (h-independent uniform condition number bound):
    # |m_0| - 2*|m_1| = 26/24 - 2/24 = 1 > 0 => all eigenvalues in [1, 28/24 = 7/6]
    m0 = Fraction(26, 24)
    m1 = Fraction(-1, 24)
    gersh_min = abs(m0) - 2 * abs(m1)
    gersh_max = abs(m0) + 2 * abs(m1)
    assert gersh_min == Fraction(1)
    assert gersh_max == Fraction(7, 6)
    assert Fraction(1) / gersh_min == Fraction(1)
    checks += 3
    transcript.append(("mimetic_K4_Gersh", str(gersh_min), str(gersh_max)))

    # 4. Exact 6th-order stencil (K=6): solve/verify shifts {-5/2, -3/2, -1/2, 1/2, 3/2, 5/2}
    # Weights: +2250/1920, -125/1920, +9/1920 -> sum = 0, exact moments ell = 0..5!
    g6_weights = {
        -5: Fraction(-9, 1920),
        -3: Fraction(125, 1920),
        -1: Fraction(-2250, 1920),
        1: Fraction(2250, 1920),
        3: Fraction(-125, 1920),
        5: Fraction(9, 1920),
    }
    for ell in range(6):
        val = sum(w * (Fraction(two_s, 2) ** ell) for two_s, w in g6_weights.items())
        assert val == (Fraction(1) if ell == 1 else Fraction(0))
        checks += 1
    # Check 6th-order Toeplitz L6 symbols: m0 = (2250 - 125 + 9)/1920 = 2134/1920, m1 = -116/1920, m2 = 9/1920!
    m6_0 = Fraction(2250 - 125 + 9, 1920)
    m6_1 = Fraction(-125 + 9, 1920)
    m6_2 = Fraction(9, 1920)
    assert m6_0 - m6_1 == Fraction(2250, 1920)
    assert m6_1 - m6_2 == Fraction(-125, 1920)
    assert abs(m6_0) > 2 * (abs(m6_1) + abs(m6_2))  # strictly diagonally dominant!
    checks += 3
    transcript.append(("mimetic_K6_m0", str(m6_0)))

    payload = "|".join(str(x) for x in transcript)
    cert = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
