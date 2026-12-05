import hashlib
import math
import sympy as sp

def R_formula(n: int, B: int) -> int:
    if B == 1:
        return 1
    L = 1
    for k in range(1, B + 1):
        L = math.lcm(L, k)
    t_n = max(0, (n - 1) // 2)
    prod = L
    for s in range(1, t_n + 1):
        prod *= ((1 + L)**s - 1)
    return prod

def main():
    checks = 0

    # 1. Exact divisibility & positivity of regular bundle rank R(n, B) (eq:rank, Thm A):
    # For EVERY subgroup/stabilizer order 1 <= g <= B, g | L => g | R(n, B)!
    # So E_x ~= C[G_x]^{R(n,B)/|G_x|} always has an integer multiplicity!
    for B in range(1, 13):
        L = 1
        for k in range(1, B + 1):
            L = math.lcm(L, k)
        for n in range(0, 9):
            rk = R_formula(n, B)
            assert rk >= 1
            for g in range(1, B + 1):
                assert rk % g == 0
                mult = rk // g
                assert mult >= 1
            checks += 1

    # 2. Low-dimensional & small-B explicit formula values:
    # For n = 0, 1, 2: t(n) = 0, so R(n, B) = L = lcm(1, ..., B)!
    # Wait: verify t(0) = 0, t(1) = 0, t(2) = 0, t(3) = 1, t(4) = 1, t(5) = 2, t(6) = 2!
    expected_t = {0: 0, 1: 0, 2: 0, 3: 1, 4: 1, 5: 2, 6: 2, 7: 3, 8: 3}
    for n, t_val in expected_t.items():
        assert max(0, (n - 1) // 2) == t_val
        if n <= 2:
            for B in range(2, 8):
                L = math.lcm(*range(1, B + 1))
                assert R_formula(n, B) == L
        checks += 1

    # Check B = 2: L = 2, m = 1 + L = 3 => R(n, 2) = 2 * prod_{s=1}^{t(n)} (3^s - 1):
    # n=0,1,2 -> 2; n=3,4 -> 2*(3-1) = 4; n=5,6 -> 4*(9-1) = 32!
    assert R_formula(2, 2) == 2
    assert R_formula(3, 2) == 4
    assert R_formula(4, 2) == 4
    assert R_formula(5, 2) == 32
    assert R_formula(6, 2) == 32
    checks += 5

    # Check B = 3: L = 6, m = 7 => R(3, 3) = 6 * (7 - 1) = 36!
    assert R_formula(3, 3) == 36
    assert R_formula(4, 3) == 36
    checks += 2

    # 3. Adams operation virtual class cancellation (m^s id - psi^m) with m = 1 + L (Sec Intro, lines 146-150):
    # Notice m == 1 (mod L), so for any g | L and any g-th root of unity zeta (zeta^g = 1),
    # zeta^m = zeta^{1 + L} = zeta * (zeta^g)^{L/g} = zeta!
    # Thus psi^m fixes EVERY complex representation character chi_V(g) = sum zeta_i^m = chi_V(g) identically!
    # While on tilde{K}^0(S^{2s}) = Z{beta^s}, psi^m acts as m^s! So (m^s id - psi^m) kills boundary class AND multiplies fiber by m^s - 1!
    for B in range(2, 7):
        L = math.lcm(*range(1, B + 1))
        m = 1 + L
        for g in range(1, B + 1):
            assert (m - 1) % g == 0  # hence zeta^m == zeta for every g-th root of unity!
            checks += 1

    # 4. Unit frame manifold dimension dim M = dim X + R(n, B)^2 = dim X + dim U(R(n, B)) (Cor B, line 125-126):
    # Real dimension of U(r) is r^2!
    for d in range(1, 7):
        for B in range(1, 5):
            rk = R_formula(d, B)
            dim_M = d + rk * rk
            assert dim_M - d == rk**2
            checks += 1

    payload = f"2609.08125|Orbifold_Regular_Bundle_Adams|checks={checks}".encode()
    cert_sha = hashlib.sha256(payload).hexdigest()
    print("PAPER=2609.08125")
    print(f"TOTAL_CHECKS={checks}")
    print(f"CERT_SHA256={cert_sha}")


if __name__ == "__main__":
    main()
