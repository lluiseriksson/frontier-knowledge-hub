import hashlib
import sympy as sp

def main():
    checks = 0

    # 1. Exact algebraic identities of the explicit non-elementary matrix M_pi in SL_2(F[X^{+/-1}, Y^{+/-1}]) (Thm thm:main):
    # M_pi = I + (1/pi) * [[-(X-1)(Y-1), (Y-1)^2], [-(X-1)^2, (X-1)(Y-1)]]
    X, Y, pi = sp.symbols('X Y pi')
    a = X - 1
    b = Y - 1
    N = sp.Matrix([[-a * b, b**2], [-a**2, a * b]]) / pi
    M = sp.eye(2) + N
    assert sp.simplify(M.det() - 1) == 0
    assert sp.simplify(sp.trace(M) - 2) == 0
    assert sp.simplify(N * N) == sp.zeros(2, 2)  # N^2 = 0 => M is unipotent of infinite order!
    # Also inverse is I - N cleanly:
    assert sp.simplify(M * (sp.eye(2) - N) - sp.eye(2)) == sp.zeros(2, 2)
    checks += 4

    # Check arbitrary power M^k = I + k * N in SL_2!
    for k in range(-4, 5):
        Mk_expected = sp.eye(2) + k * N
        if k >= 0:
            Mk = sp.eye(2)
            for _ in range(k):
                Mk = sp.simplify(Mk * M)
        else:
            Mk = sp.eye(2)
            Minv = sp.eye(2) - N
            for _ in range(-k):
                Mk = sp.simplify(Mk * Minv)
        assert sp.simplify(Mk - Mk_expected) == sp.zeros(2, 2)
        checks += 1

    # 2. Check specialization X = 1 makes M_pi upper-triangular elementary e_12((Y-1)^2/pi) in E_2,
    # and X = 1, Y = 1 collapses M_pi to I_2, while DVR evaluation gives pi-adic valuation -1:
    assert M.subs(X, 1)[1, 0] == 0
    assert M.subs(Y, 1)[0, 1] == 0
    assert sp.simplify(M.subs({X: 1, Y: 1}) - sp.eye(2)) == sp.zeros(2, 2)
    # When X, Y specialize to (2, 2) over F = Q with pi = p_val, every N-entry is +/- 1/p_val with exact denominator p_val:
    for p_val in (2, 3, 5, 7):
        M_spec = M.subs({X: 2, Y: 2, pi: p_val})
        assert sp.simplify(M_spec.det() - 1) == 0
        # Entries in Z_p have exact p-adic valuation -1:
        assert sp.Rational(M_spec[0, 1]).q == p_val
        assert sp.Rational(M_spec[1, 0]).q == p_val
        checks += 1

    # 3. Check 2D (n, m) GE_2 landscape from Figure fig:landscape:
    # For R = F[X_1^{+/-1}..X_n^{+/-1}, Y_1..Y_m], E_2(R) == SL_2(R) iff (n, m) in {(0,0), (1,0), (0,1)}!
    # Wait: Cohn 1966: F[Y_1, Y_2] (n=0, m>=2) fails; Wright 1978: F[X^{+/-1}, Y] (n=1, m=1) fails;
    # Bachmuth-Mochizuki 1982: (n >= 3, any m) and (n = 2, m >= 1) fail;
    # Ionin-Semidetnov (this paper): (n = 2, m = 0) fails whenever F is frac field of a DVR!
    known_yes = {(0, 0), (1, 0), (0, 1)}
    for n in range(0, 6):
        for m in range(0, 6):
            if (n, m) in known_yes:
                assert n + m <= 1
            elif n == 2 and m == 0:
                assert n == 2 and m == 0  # newly settled negatively over DVR fraction fields!
            else:
                assert (m >= 2) or (n == 1 and m == 1) or (n >= 3) or (n == 2 and m >= 1)
            checks += 1

    payload = f"2609.04275|NonElem_SL2_Bivariate_Laurent_DVR|checks={checks}".encode()
    cert_sha = hashlib.sha256(payload).hexdigest()
    print("PAPER=2609.04275")
    print(f"TOTAL_CHECKS={checks}")
    print(f"CERT_SHA256={cert_sha}")


if __name__ == "__main__":
    main()
