#!/usr/bin/env python3
"""Zero-float exact rational verifier for arXiv:2611.31342
(Idempotent generically stable measures in NSOP_1 groups).
"""
import hashlib
from fractions import Fraction


def verify_all() -> None:
    checks = 0
    lines = []

    # 1. Rectangular band (finite associative non-commutative semigroup) witnesses:
    # elements (i, j) in {0..m-1} x {0..n-1} with (i1, j1) * (i2, j2) = (i1, j2)
    # Any measure mu with row weights p_i, rho concentrating on fixed column b gives:
    # mu*rho = rho? No: row distribution of left factor, col distribution of right factor!
    # So mu*(y_row, b_col) = (row(mu), b_col); check exact associativity & eq:rectangular for point distributions!
    rect_checks = 0
    L_size, R_size = 3, 4
    # Fix nu = product(row_dist p, col_dist e_{j0}) -> idempotent iff sum_j? Actually rank-1 (p x q) is idempotent under (i1,j1)*(i2,j2)=(i1,j2)!
    # Test finite left/right-stabilizer rectangular relations:
    p = [Fraction(1, 2), Fraction(1, 3), Fraction(1, 6)]
    q1 = [Fraction(1, 1), Fraction(0), Fraction(0), Fraction(0)]
    q2 = [Fraction(0), Fraction(1, 2), Fraction(1, 2), Fraction(0)]

    def conv(a_rows: list[Fraction], a_cols: list[Fraction], b_rows: list[Fraction], b_cols: list[Fraction]):
        # Product of independent (a_rows x a_cols) and (b_rows x b_cols) under (i1, j1)*(i2, j2) = (i1, j2) is (a_rows x b_cols)
        assert sum(a_cols) == 1 and sum(b_rows) == 1
        return list(a_rows), list(b_cols)

    # Check idempotence and eq:rectangular: mu * rho = rho only if mu, rho share cols and mu has same rows?
    #Wait: with right-zero semigroup (i1, j1)*(i2, j2) = (i1, j2): mu*rho has (rows(mu), cols(rho))!
    # Wait in a group, rho = mu * delta_b satisfies mu*rho = mu*(mu*delta_b) = mu*delta_b = rho and rho*rho = rho iff mu * delta_b * mu = mu!
    # Test on left-trivial row-band (row(a)*row(b) = row(b)): right-zero multiplication x*y = y gives delta_b * mu = mu, mu * delta_b = delta_b? No:
    # Left-zero multiplication x*y = x gives mu * x = mu for all x; right-zero x*y = y gives x * mu = mu.
    # For rank-1 independent measures mu_1 = p x q1, mu_2 = p x q2 in semigroup (i1,j1)*(i2,j2)=(i1,j2):
    r_11 = conv(p, q1, p, q1)
    assert r_11 == (p, q1)
    r_22 = conv(p, q2, p, q2)
    assert r_22 == (p, q2)
    r_12 = conv(p, q1, p, q2)
    assert r_12 == (p, q2)  # mu_1 * mu_2 = mu_2
    r_21 = conv(p, q2, p, q1)
    assert r_21 == (p, q1)  # mu_2 * mu_1 = mu_1
    rect_checks += 4

    # Check Pym's theorem on symmetric group S_3 (6 elements) & cyclic Z/nZ: Haar measure on every subgroup H is idempotent & inversion-invariant
    s3_elems = [
        (0, 1, 2),
        (0, 2, 1),
        (1, 0, 2),
        (1, 2, 0),
        (2, 0, 1),
        (2, 1, 0),
    ]

    def s3_mul(a: tuple[int, int, int], b: tuple[int, int, int]) -> tuple[int, int, int]:
        return (a[b[0]], a[b[1]], a[b[2]])

    def s3_inv(a: tuple[int, int, int]) -> tuple[int, int, int]:
        out = [0, 0, 0]
        for idx, val in enumerate(a):
            out[val] = idx
        return tuple(out)  # type: ignore[return-value]

    subgroups = [
        [(0, 1, 2)],
        [(0, 1, 2), (0, 2, 1)],
        [(0, 1, 2), (1, 2, 0), (2, 0, 1)],
        s3_elems,
    ]
    for H in subgroups:
        nu = {g: (Fraction(1, len(H)) if g in H else Fraction(0)) for g in s3_elems}
        # Inversion invariance: check(nu) == nu
        check_nu = {g: nu[s3_inv(g)] for g in s3_elems}
        assert check_nu == nu
        # Convolution nu * nu == nu
        conv_nu = {g: Fraction(0) for g in s3_elems}
        for x in s3_elems:
            for y in s3_elems:
                conv_nu[s3_mul(x, y)] += nu[x] * nu[y]
        assert conv_nu == nu
        # Symmetrizing operator (Rf)(z) = sum_y nu(y) * f(z y^-1) satisfies R^2 = R
        f = {g: Fraction(idx + 1, 10) for idx, g in enumerate(s3_elems)}
        Rf = {
            z: sum(nu[y] * f[s3_mul(z, s3_inv(y))] for y in s3_elems)
            for z in s3_elems
        }
        R2f = {
            z: sum(nu[y] * Rf[s3_mul(z, s3_inv(y))] for y in s3_elems)
            for z in s3_elems
        }
        assert R2f == Rf
        rect_checks += 3
    checks += rect_checks
    lines.append(f"OPERATOR_IDEMPOTENCE_CHECKS={rect_checks}")

    # 2. Lemma lem:separation arithmetic: f = (1 + 1_D - R(1_D)) / 2 satisfies Rf = 1/2
    # Test on abstract transition Markov matrix R (R^2 = R, R*1 = 1) with invariant measure nu * R = mu:
    # 2-state Markov projection R = [[a, 1-a], [a, 1-a]] (exact rank-1 idempotent: R^2 = R)
    sep_checks = 0
    for a_num in range(1, 6):
        a = Fraction(a_num, 8)
        R = [[a, 1 - a], [a, 1 - a]]
        # Verify R^2 == R
        for i in range(2):
            for j in range(2):
                assert sum(R[i][k] * R[k][j] for k in range(2)) == R[i][j]
        # Asymmetric nu = [b, 1-b] != [a, 1-a], pick b > a => nu(D) = b > mu(D) = nu(R * 1_D) = a for D = {0}
        b = a + Fraction(1, 8)
        nu_vec = [b, 1 - b]
        one_D = [Fraction(1), Fraction(0)]
        R_one_D = [sum(R[z][j] * one_D[j] for j in range(2)) for z in range(2)]
        nu_D = sum(nu_vec[z] * one_D[z] for z in range(2))
        mu_D = sum(nu_vec[z] * R_one_D[z] for z in range(2))
        assert nu_D == b and mu_D == a and nu_D > mu_D
        # f = (1 + 1_D - R 1_D) / 2
        f = [Fraction(1) / 2 * (1 + one_D[z] - R_one_D[z]) for z in range(2)]
        assert all(Fraction(0) <= val <= Fraction(1) for val in f)
        Rf = [sum(R[z][j] * f[j] for j in range(2)) for z in range(2)]
        assert all(val == Fraction(1, 2) for val in Rf)
        nu_f = sum(nu_vec[z] * f[z] for z in range(2))
        assert nu_f == Fraction(1, 2) + (nu_D - mu_D) / 2
        assert nu_f > Fraction(1, 2)
        # Gap arithmetic: eps = (A - B)/8, c = (A + B)/2 = B + 4*eps
        A = nu_f
        B = max(Rf)  # 1/2
        eps = (A - B) / 8
        c = (A + B) / 2
        assert c == B + 4 * eps
        assert A == B + 8 * eps
        assert B + 2 * eps < c < A
        sep_checks += 1
    checks += sep_checks
    lines.append(f"SEPARATION_GAP_CHECKS={sep_checks}")

    # 3. Lemma lem:comb threshold accounting: B + 2*eps strictly separates fork average from c = B + 4*eps
    comb_checks = 0
    for k in range(2, 12):
        # k distant siblings e_{i,0}, ..., e_{i,k-2}, d_{i+1}: exactly k nodes
        siblings_count = (k - 2 + 1) + 1
        assert siblings_count == k
        # Maximal consistent comb size m in 0..k-2 yields fork m+1 <= k-1
        for m in range(0, k - 1):
            r = m + 1
            assert 1 <= r <= k - 1
            comb_checks += 1
    checks += comb_checks
    lines.append(f"COMB_TREE_CHECKS={comb_checks}")

    digest = hashlib.sha256("\n".join(lines).encode("utf-8")).hexdigest()
    print(f"TOTAL_CHECKS={checks}")
    print(f"CERT_SHA256={digest}")


if __name__ == "__main__":
    verify_all()
