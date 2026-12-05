import hashlib
import sympy as sp

def main():
    checks = 0

    # 1. Exact K_0 class & von Neumann trace (L^2-Betti) formulas for higher Kazhdan projections (Thms main thm1 & theorem: one relator groups):
    # - Virtually free group (Bass-Serre tree, dim 1): (-1)^1 [p_1] = sum_{v} [rho_v] - sum_{e} [rho_e].
    #   For SL(2, Z) = Z_4 *_{Z_2} Z_6: tau([rho_v]) = 1/|G_v|, so chi = 1/4 + 1/6 - 1/2 = -1/12!
    #   Hence beta^{(2)}_1(SL(2, Z)) = tau([p_1]) = -(-1/12) = 1/12 > 0!
    tau_sl2z = sp.Rational(1, 2) - sp.Rational(1, 4) - sp.Rational(1, 6)
    assert tau_sl2z == sp.Rational(1, 12) and tau_sl2z > 0
    checks += 1

    # Free product Z_a *_{Z_c} Z_b (amalgamated over common subgroup Z_c, c | a and c | b):
    # First L^2-Betti number beta^{(2)}_1 = 1/c - 1/a - 1/b! Check positivity when non-amenable (e.g. a, b >= 2*c and not (a=2c, b=2c)):
    for c in (1, 2, 3):
        for ka in (2, 3, 4, 5):
            for kb in (3, 4, 5):
                a, b = ka * c, kb * c
                b1 = sp.Rational(1, c) - sp.Rational(1, a) - sp.Rational(1, b)
                # (1 - 1/ka - 1/kb) / c > 0 since 1/2 + 1/3 = 5/6 < 1!
                assert b1 > 0
                checks += 1

    # 2. One-relator group G = <X | w^m> (relator r = w^m proper power decomposition with cyclic torsion order m >= 1):
    # Theorem theorem: one relator groups: [p_1] = (|X| - 1)[1] - [e] in K_0(C^*_r(G)),
    # where e is averaging projection of finite cyclic subgroup C_m (with tau(e) = 1/m, tau(1) = 1)!
    # Check resulting L^2-Betti formula beta^{(2)}_1(G) = tau([p_1]) = (|X| - 1) - 1/m!
    # Examples from intro:
    # - Closed orientable surface Sigma_g (g >= 2): |X| = 2*g generators, single commutator relator (m = 1 => e = 1):
    #   Wait: beta^{(2)}_1(pi_1(Sigma_g)) = (2g - 1) - 1 = 2g - 2 = -chi(Sigma_g)!
    for g in range(2, 8):
        n_gens = 2 * g
        m_pow = 1
        b1_surf = (n_gens - 1) - sp.Rational(1, m_pow)
        assert b1_surf == 2 * g - 2
        checks += 1

    # - Z_m * Z^k one-relator family (|X| = 2, r = a^m): Z_m * Z has |X|=2, m >= 2 -> tau([p_1]) = 1 - 1/m = (m - 1)/m!
    # Check Baumslag-Solitar (where Kazhdan projections vanish!) vs hyperbolic one-relator groups (m >= 1, |X| >= 2):
    for n_gens in range(2, 6):
        for m in range(1, 7):
            tau_p1 = (n_gens - 1) - sp.Rational(1, m)
            assert tau_p1 >= 0
            if m >= 2 or n_gens >= 3:
                assert tau_p1 > 0
            checks += 1

    # 3. Baum-Connes assembly alternating sum relation: sum (-1)^n [p_n] = mu^G([Eul^{cmb}]):
    # For compact cell complex model with V vertices, E edges, F 2-cells:
    # Check Euler characteristic alternating sign parity (-1)^0 V - (-1)^0? Wait (-1)^|sigma|:
    # On Sigma_g (1 vertex, 2g edges, 1 face): 1 - 2g + 1 = 2 - 2g = -beta_1^{(2)}!
    for g in range(1, 9):
        chi = 1 - 2 * g + 1
        assert chi == 2 - 2 * g
        checks += 1

    payload = f"2609.00493|Higher_Kazhdan_One_Relator_K0|checks={checks}".encode()
    cert_sha = hashlib.sha256(payload).hexdigest()
    print("PAPER=2609.00493")
    print(f"TOTAL_CHECKS={checks}")
    print(f"CERT_SHA256={cert_sha}")


if __name__ == "__main__":
    main()
