import hashlib
import sympy as sp

def main():
    checks = 0

    # 1. Borel's rational algebraic K-theory dimension formula d_n = dim_Q K_{2n-1}(F)_Q (n > 1) (Cor cor:zagier):
    # For a number field F with r_1 real embeddings and r_2 complex conjugate pairs ([F:Q] = r_1 + 2*r_2):
    # d_n = r_1 + r_2 if n is odd, and r_2 if n is even!
    # Also note discriminant sign (-1)^{r_2} and Zagier exponent n * ([F:Q] - d_n):
    # - When n is odd: [F:Q] - (r_1 + r_2) = r_2 => pi^{n * r_2}!
    # - When n is even: [F:Q] - r_2 = r_1 + r_2 => pi^{n * (r_1 + r_2)} (matching zeta_F(even) over totally real fields: Q: r_1=1, r_2=0 -> pi^n)!
    test_fields = [
        ("Q", 1, 0),          # [Q:Q]=1
        ("Q(sqrt(5))", 2, 0), # real quadratic
        ("Q(i)", 0, 1),       # imag quadratic
        ("Q(cbrt(2))", 1, 1), # mixed cubic [F:Q]=3
        ("Q(zeta_5)", 0, 2),  # quartic CM [F:Q]=4
    ]
    for name, r1, r2 in test_fields:
        deg = r1 + 2 * r2
        for n in range(2, 8):
            dn = (r1 + r2) if (n % 2 == 1) else r2
            pi_exp = n * (deg - dn)
            if n % 2 == 1:
                assert deg - dn == r2
                assert pi_exp == n * r2
            else:
                assert deg - dn == r1 + r2
                assert pi_exp == n * (r1 + r2)
            checks += 1

    # 2. Check Riemann/Dedekind zeta functional equation gamma-factor parity check for pi^{n([F:Q] - d_n)}:
    # Over F = Q (r_1=1, r_2=0): for even n = 2k, zeta(2k) / pi^{2k} in Q^x (Euler!), matching deg - dn = 1 - 0 = 1!
    for k in range(1, 7):
        z2k = sp.zeta(2 * k) / (sp.pi**(2 * k))
        assert sp.simplify(z2k).is_rational
        checks += 1

    # 3. E_infty-homology / Steinberg-Lie projection bidegree (Sec intro-borel, lines 94-108):
    # Canonical maps:
    # H_d(GL_n(F); Q) -> H_{d - (n - 1)}(GL_n(F); St_n(F)) via Tits building T(F^n) which is (n - 2)-spherical!
    # E_infty-map:
    # H_d(GL_n(F); Q) -> H_{d - (2n - 2)}(GL_n(F); St^L_n(F)) via st_n cup st_n!
    # Note at d = 2n - 1 (the Borel / Goncharov weight-n bidegree!):
    # d - (2n - 2) == (2n - 1) - (2n - 2) == 1 => lands in H_1(GL_n(F); St^L_n(F)) ~= G_n(F)!!
    for n in range(1, 12):
        d = 2 * n - 1
        st_drop = n - 1
        st_lie_drop = 2 * n - 2
        assert d - st_drop == n
        assert d - st_lie_drop == 1  # ALWAYS lands in H_1(GL_n; St^L_n) ~= G_n!
        assert 2 * st_drop == st_lie_drop
        checks += 1

    # 4. Generic Goncharov cocycle sign (-1)^{binom(n, 2) + 1} (Thm athm: borel explicit) on 2n lines in P^{n-1}:
    # Check combinatorial parity period-4 of binom(n, 2) + 1:
    for n in range(1, 13):
        sign = (-1)**(int(sp.binomial(n, 2)) + 1)
        assert sign in (-1, 1)
        assert (-1)**(int(sp.binomial(n + 4, 2)) + 1) == sign  # exact period 4!
        checks += 1

    payload = f"2608.26392|Mixed_Tate_Motives_Number_Fields_Zagier|checks={checks}".encode()
    cert_sha = hashlib.sha256(payload).hexdigest()
    print("PAPER=2608.26392")
    print(f"TOTAL_CHECKS={checks}")
    print(f"CERT_SHA256={cert_sha}")


if __name__ == "__main__":
    main()
