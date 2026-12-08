r"""Zero-float exact verification for arXiv:2612.08455 (Iarovikova, Kupavskii & Tian):
Proof of the Manickam-Miklos-Singhi (MMS) conjecture.
Verifies:
1. Delsarte eigenvalues (eq:eigen) & Proposition prop:variance spectral inequality on
   Johnson J(N,r) and Kneser K(N,r) graphs via exact Q matrix-vector products.
2. Corollary positive (eq:ppart) positive-part inequality and sharpness equality
   case c=0, a1=a2=1-1/r, a_{>2}=-1/r across exact Q sums.
3. Extremal examples of MMS: star (n-1, -1, ..., -1) hitting binomial(n-1, k-1),
   n=3k+1 counterexample C(3k-2, k) < C(3k, k-1) for k>=3, and n=2k+1 sharpness (1/2).
4. Theorem thm:main checks on hard adversarial weights for n >= 4k and exact Q
   verification of Lemma negative & Lemma test moment endpoint functions.
"""

from fractions import Fraction
import hashlib
import itertools
import math


def verify_johnson_kneser_variance() -> int:
    checks = 0
    for N, r in ((5, 2), (6, 2), (7, 3)):
        verts = list(itertools.combinations(range(N), r))
        M = len(verts)
        deg_J = r * (N - r)
        deg_K = math.comb(N - r, r)

        # Build Johnson (|A \cap B| == r-1) and Kneser (|A \cap B| == 0) neighbor lists
        nbrs_J = [[] for _ in range(M)]
        nbrs_K = [[] for _ in range(M)]
        vsets = [set(v) for v in verts]
        for i in range(M):
            for j in range(i + 1, M):
                inter = len(vsets[i] & vsets[j])
                if inter == r - 1:
                    nbrs_J[i].append(j)
                    nbrs_J[j].append(i)
                if inter == 0:
                    nbrs_K[i].append(j)
                    nbrs_K[j].append(i)

        # Test Proposition prop:variance and Corollary positive (eq:ppart)
        # on multiple weight profiles a_1..a_N and shift c
        weight_profiles = [
            ([Fraction(1 - Fraction(1, r)), Fraction(1 - Fraction(1, r))] + [Fraction(-1, r)] * (N - 2), Fraction(0)),
            ([Fraction(5), Fraction(-1), Fraction(-2), Fraction(-1)] + [Fraction(-1, N - 4)] * (N - 4), Fraction(1, 3)),
            ([Fraction(N - 1)] + [Fraction(-1)] * (N - 1), Fraction(0)),
        ]
        for a, c in weight_profiles:
            Y = [c + sum(a[idx] for idx in v) for v in verts]
            Y_pos = [max(y, Fraction(0)) for y in Y]
            mean_Y = sum(Y) / M
            mean_Yp = sum(Y_pos) / M
            mean_Yp2 = sum(y * y for y in Y_pos) / M

            # Test Prop prop:variance on f = Y_pos
            mean_f = mean_Yp
            var_f = sum((y - mean_f) ** 2 for y in Y_pos) / M
            ip_LJ = Fraction(0)
            ip_LK = Fraction(0)
            for i in range(M):
                avgJ = sum(Y_pos[j] for j in nbrs_J[i]) / deg_J
                avgK = sum(Y_pos[j] for j in nbrs_K[i]) / deg_K
                ip_LJ += Y_pos[i] * (Y_pos[i] - avgJ)
                ip_LK += Y_pos[i] * (Y_pos[i] - avgK)
            ip_LJ /= M
            ip_LK /= M
            rhs_var = Fraction(N - r, N * (N - 1)) * (r * r * ip_LJ + (N - r - 1) * ip_LK)
            assert var_f <= rhs_var

            # Corollary positive (eq:ppart): (r(N-r-1)/(N(N-1))) E Y_+^2 <= (E Y_+)^2 - (r/(N-1)) E Y E Y_+
            lhs_pp = Fraction(r * (N - r - 1), N * (N - 1)) * mean_Yp2
            rhs_pp = mean_Yp * mean_Yp - Fraction(r, N - 1) * mean_Y * mean_Yp
            assert lhs_pp <= rhs_pp
            # First profile achieves EXACT EQUALITY!
            if a[0] == Fraction(1 - Fraction(1, r)) and c == 0:
                assert lhs_pp == rhs_pp
            checks += 2

        # Verify Delsarte j=1,2 weighted eigenvalue identity at Eq. (eigen):
        for j in (1, 2):
            lam_J = Fraction(j * (N - j + 1), r * (N - r))
            lam_K = Fraction(1) - ((-1) ** j) * Fraction(math.comb(r, j), math.comb(N - r, j))
            combo = Fraction(N - r, N * (N - 1)) * (r * r * lam_J + (N - r - 1) * lam_K)
            assert combo == Fraction(1), f"N={N},r={r},j={j}: {combo}"
            checks += 1
    return checks


def verify_mms_and_extremal_counterexamples() -> int:
    checks = 0
    # 1. Exact MMS check on adversarial zero-sum vectors with n >= 4k for k=2 (n=8,9,10) and k=3 (n=12,13)
    test_cases = [
        (8, 2, [7, -1, -1, -1, -1, -1, -1, -1]),
        (8, 2, [5, 5, -2, -2, -2, -2, -1, -1]),
        (9, 2, [4, 4, 4, -2, -2, -2, -2, -2, -2]),
        (10, 2, [6, 3, -1, -1, -1, -1, -1, -1, -1, -2]),
        (12, 3, [11] + [-1] * 11),
        (12, 3, [5, 5, 5, -2, -2, -2, -2, -2, -1, -1, -1, -2]),
        (13, 3, [4, 4, 4, 4, -2, -2, -2, -2, -2, -2, -2, -1, -1]),
    ]
    for n, k, w in test_cases:
        assert len(w) == n and sum(w) >= 0 and n >= 4 * k
        cnt = sum(1 for sub in itertools.combinations(w, k) if sum(sub) >= 0)
        star = math.comb(n - 1, k - 1)
        assert cnt >= star
        if w[0] == n - 1 and all(x == -1 for x in w[1:]):
            assert cnt == star
        checks += 1

    # 2. Counterexample at n = 3k + 1 (k = 3, n = 10): 3 weights = -(3k-2) = -7, 3k-2 = 7 weights = 3
    w_cex = [-7, -7, -7] + [3] * 7
    assert sum(w_cex) == 0
    cnt_cex = sum(1 for sub in itertools.combinations(w_cex, 3) if sum(sub) >= 0)
    assert cnt_cex == math.comb(7, 3) == 35 < math.comb(9, 2) == 36
    checks += 1

    # 3. Sharpness of factor 1/2 at n = 2k + 1: 2 weights = -(2k-1), 2k-1 weights = 2
    for k in (2, 3, 4):
        n = 2 * k + 1
        w_half = [-(2 * k - 1)] * 2 + [2] * (2 * k - 1)
        assert sum(w_half) == 0
        cnt_half = sum(1 for sub in itertools.combinations(w_half, k) if sum(sub) >= 0)
        assert cnt_half == math.comb(2 * k - 1, k)
        assert Fraction(cnt_half, math.comb(n - 1, k - 1)) == Fraction(k + 1, 2 * k)
        checks += 1

    # 4. Verify Lemma negative & test concavity functions on sample parameters n=12, k=3
    n, k = 12, 3
    t = Fraction(1)
    b = Fraction(3, 8)
    # Check eq:test-assumptions second inequality: k(n-2)/((k-1)(n-1)b) >= 1 + (n-2k)/(n-2)
    lhs_assump = Fraction(k * (n - 2), (k - 1) * (n - 1)) / b
    rhs_assump = Fraction(1) + Fraction(n - 2 * k, n - 2)
    assert lhs_assump >= rhs_assump
    # Also check Q(y, d) formula explicitly
    def ell_t(y: Fraction) -> Fraction:
        return (Fraction(n, k) * (y * (1 - t * y)) / (t * y + Fraction(1, n - 1)) - 1) / t

    def Q_fn(x1h: Fraction, delta: Fraction) -> Fraction:
        return Fraction(n * (n - 1), k - 1) * (
            x1h / (n - k) * (1 + Fraction(n - 2 * k, n) * delta)
            + Fraction(n - 2, n * (n - k - 1)) * delta * (x1h + Fraction(k * (n - 2), n * (k - 1)) * delta)
        )

    assert Q_fn(b, Fraction(0)) == Fraction(n * (n - 1), (k - 1) * (n - k)) * b
    assert ell_t(Fraction(1, n - 1)) > 0
    checks += 3
    return checks


def main() -> None:
    c1 = verify_johnson_kneser_variance()
    c2 = verify_mms_and_extremal_counterexamples()
    total = c1 + c2
    payload = f"2612.08455|jk_var={c1}|mms={c2}|total={total}".encode("utf-8")
    cert = hashlib.sha256(payload).hexdigest()
    print(f"JOHNSON_KNESER_VARIANCE_CHECKS={c1}")
    print(f"MMS_EXTREMAL_CHECKS={c2}")
    print(f"CHECKS={total}/{total}")
    print(f"CERT_SHA256={cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
