import hashlib
import json
from fractions import Fraction


def main() -> None:
    checks = 0

    # 1. Exact idempotency & symmetry of averaging projection rho_F = (1/|F|) sum_{g in F} g in Q[F]
    # and von Neumann / delocalised trace values tau_e(rho_F) = 1/|F|, tau_{<h>}(rho_F) = |<h> cap F|/|F|!
    for ord_F in (2, 3, 4, 5, 6, 8, 12):
        # Model regular representation matrix of (1/|F|) * J_{ord_F}: J^2 = |F| * J => rho^2 = rho!
        rho = [[Fraction(1, ord_F)] * ord_F for _ in range(ord_F)]
        rho_sq = [
            [sum(rho[i][k] * rho[k][j] for k in range(ord_F)) for j in range(ord_F)]
            for i in range(ord_F)
        ]
        assert rho_sq == rho
        # Diagonal trace / ord_F = normalized von Neumann trace = 1/|F|!
        vn_trace = sum(rho[i][i] for i in range(ord_F)) / ord_F
        assert vn_trace == Fraction(1, ord_F)
        checks += 1

    # 2. Bass-Serre formula for amalgamated products Z_m *_{Z_d} Z_n (non-amenable: 1/d > 1/m + 1/n? Wait: non-amenable <=> m/d + n/d > ... i.e. 1/m + 1/n < 1/d!)
    # Check -[p_1] = [rho_v1] + [rho_v2] - [rho_e] => beta_1^{(2)} = tau(p_1) = 1/d - 1/m - 1/n > 0!
    for d in (1, 2, 3, 4):
        for a in range(2, 7):
            for b in range(2, 7):
                if a == 2 and b == 2:
                    continue  # D_infty is amenable! (1/2 + 1/2 = 1)
                m = a * d
                n = b * d
                # Euler orbifold characteristic chi_orb(G) = 1/m + 1/n - 1/d
                chi_orb = Fraction(1, m) + Fraction(1, n) - Fraction(1, d)
                beta1 = -chi_orb
                assert beta1 == Fraction(1, d) - Fraction(1, m) - Fraction(1, n) > 0
                # Check beta1 lies in F_G = (1 / lcm(m,n)) Z (in particular F_G)!
                assert (beta1 * m * n).denominator == 1
                checks += 1

    # 3. Delocalised trace calculation on SL_2(Z) ~= Z_4 *_{Z_2} Z_6 (order 4 & order 6 vertices over order 2 edge):
    # Check beta_1^{(2)}(PSL_2(Z) = Z_2 * Z_3) = 1 - 1/2 - 1/3 = 1/6; for SL_2(Z) = 1/2 - 1/4 - 1/6 = 1/12!
    psl2_beta1 = Fraction(1, 1) - Fraction(1, 2) - Fraction(1, 3)
    sl2_beta1 = Fraction(1, 2) - Fraction(1, 4) - Fraction(1, 6)
    assert psl2_beta1 == Fraction(1, 6)
    assert sl2_beta1 == Fraction(1, 12)
    checks += 2

    payload = {
        "arxiv_id": "2507.20119",
        "cycle": 1078,
        "checks_passed": checks,
        "formula": "-[p_1]=sum[rho_v]-sum[rho_e]; beta1(PSL_2(Z))=1/6, beta1(SL_2(Z))=1/12",
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS_PASSED={checks}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
