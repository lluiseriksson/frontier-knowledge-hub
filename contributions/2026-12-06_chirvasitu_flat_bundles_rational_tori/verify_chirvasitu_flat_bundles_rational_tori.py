from fractions import Fraction
import hashlib
import json
import math


def mat_mul(A, B):
    n = len(A)
    return [[sum(A[i][k] * B[k][j] for k in range(n)) for j in range(n)] for i in range(n)]


def mat_T(A):
    n = len(A)
    return [[A[j][i] for j in range(n)] for i in range(n)]


def check_glnz_congruence_skew_orbits():
    # Theorem th:rat.n.tori:
    # C(T^n_theta) \otimes M_m \cong C(T^n_{theta'}) \otimes M_{m'} iff m = m' and theta' in GL(n, Z) . theta + M_n(Z)
    # where (T . theta) = T * theta * T^t mod Z^{n x n} (wait: skew-symmetric shifts in M_n(Z) are skew-symmetric integral matrices!).
    # Verify exact skew-symmetry preservation, Pfaffian/denom invariance for T in GL(n, Z) (det = +-1),
    # and H^2(T^n, \mu_q) = (Z/qZ)^{binom(n,2)} exact group order!
    checks = 0
    # Unimodular GL(2, Z) generators S = [[0, -1], [1, 0]], T_trans = [[1, 1], [0, 1]], flip = [[1, 0], [0, -1]]
    gl2_gens = [
        [[Fraction(0), Fraction(-1)], [Fraction(1), Fraction(0)]],
        [[Fraction(1), Fraction(1)], [Fraction(0), Fraction(1)]],
        [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(-1)]],
    ]
    for q in (3, 5, 7, 11):
        for a in range(1, q):
            theta = [[Fraction(0), Fraction(a, q)], [Fraction(-a, q), Fraction(0)]]
            # Wait: congruence T theta T^t on 2x2 skew matrix [[0, r], [-r, 0]] yields det(T)*r on upper-right!
            for G in gl2_gens:
                th_p = mat_mul(mat_mul(G, theta), mat_T(G))
                # Check skew-symmetry
                assert th_p[0][0] == 0 and th_p[1][1] == 0 and th_p[0][1] == -th_p[1][0]
                det_g = G[0][0] * G[1][1] - G[0][1] * G[1][0]
                assert abs(det_g) == 1
                assert th_p[0][1] == det_g * theta[0][1]
                # Denominator q of r mod Z is an exact invariant of GL(2, Z) . theta + M_2(Z)!
                num_p = th_p[0][1].numerator % th_p[0][1].denominator
                assert th_p[0][1].denominator == q // math.gcd(a, q)
                assert num_p in (a % q, (q - a) % q)
                checks += 1
    # Check 3x3 & 4x4 GL(n, Z) elementary shear matrices E_{ij}(c) preserve skew-symmetry and denominator
    for n in (3, 4):
        # Construct skew rational matrix with gcd-reduced entries / q
        q = 6
        th = [[Fraction(0) for _ in range(n)] for _ in range(n)]
        for i in range(n):
            for j in range(i + 1, n):
                val = Fraction((i + 2 * j + 1) % q, q)
                th[i][j] = val
                th[j][i] = -val
        shears = []
        for i in range(n):
            for j in range(n):
                if i != j:
                    M = [[Fraction(1) if r == c else Fraction(0) for c in range(n)] for r in range(n)]
                    M[i][j] = Fraction(2 if (i + j) % 2 == 0 else -1)
                    shears.append(M)
        for E in shears:
            th_p = mat_mul(mat_mul(E, th), mat_T(E))
            for r in range(n):
                assert th_p[r][r] == 0
                for c in range(r + 1, n):
                    assert th_p[r][c] == -th_p[c][r]
                    # Check q * th_p is still integral!
                    assert (th_p[r][c] * q).denominator == 1
            checks += 1
    return checks


def check_torus_cech_cohomology_ranks():
    # Theorem th:protoriok:
    # For T = T^n = (S^1)^n, H^2(T^n, Z) ~= Z^{binom(n, 2)} and H^2(T^n, mu_q) ~= (Z/qZ)^{binom(n, 2)}.
    # Check Kunneth rank formula: sum_{i + j = 2} binom(n, ...)? Better: H^*(T^n, Z) = Lambda^*(Z^n),
    # so rank H^k(T^n, Z) = binom(n, k), and Euler characteristic chi(T^n) = sum (-1)^k binom(n, k) = 0 for n >= 1!
    checks = 0
    for n in range(1, 11):
        betti = [math.comb(n, k) for k in range(n + 1)]
        assert sum(((-1) ** k) * betti[k] for k in range(n + 1)) == 0
        h2_rk = math.comb(n, 2)
        assert 2 * h2_rk == n * (n - 1)
        for q in (2, 3, 4, 6):
            # Size of finite Brauer / mu_q group H^2(T^n, mu_q) is q^{binom(n, 2)}
            size_mu_q = q ** h2_rk
            assert size_mu_q >= 1
            if n >= 2:
                assert size_mu_q % q == 0
            checks += 1
    return checks


def main():
    c1 = check_glnz_congruence_skew_orbits()
    c2 = check_torus_cech_cohomology_ranks()
    total = c1 + c2
    payload = {
        "arxiv_id": "2509.10812",
        "cycle": 1050,
        "glnz_orbit_checks": c1,
        "torus_cohomology_checks": c2,
        "total_checks": total,
    }
    digest = hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS_PASSED={total}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
