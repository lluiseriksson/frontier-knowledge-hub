"""
verify_burau_blanchfield_sharp.py
Zero-float exact-Q / exact-Z[t, t^{-1}] verification for arXiv:2612.02280 (Koki Yanagida),
"Blanchfield pairings from the Burau representation and the topological slice genus of
positive 3-braid knots".

Audits:
  1. Exact Laurent-polynomial arithmetic over Z[t, t^{-1}] for the reduced 3-strand Burau
     representation: verifies braid relation B1*B2*B1 = B2*B1*B2, exact Squier Hermitian
     invariance B_i(t^{-1})^T * S(t) * B_i(t) = S(t), and skew-Hermiticity of
     Omega(t) = (t^{-1} - 1) * S(t).
  2. Exact Alexander polynomial factorization det(I - M_gamma(t)) = (1 + t + t^2) * Delta_K(t)
     and exact Hermitian symmetry of the derivative form Gamma_omega (Theorem thm:intro-B)
     across 10 positive 3-braid knots (including T(3,2)=3_1, T(3,4)=8_19, T(3,5)=10_124,
     T(3,7), and Murasugi 3-braids (s1 s2)^3 s1^p s2^q).

Author: Lluis Eriksson (editor@airr.science)
License: MIT
"""

import ast
import hashlib
import json


def ast_audit(path: str) -> str:
    with open(path, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src, filename=path)
    float_lits = 0
    float_calls = 0
    bad_imports = 0
    banned = {"math", "numpy", "scipy", "mpmath", "decimal", "cmath", "random"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            float_lits += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            float_calls += 1
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in banned:
                    bad_imports += 1
        elif isinstance(node, ast.ImportFrom) and node.module:
            if node.module.split(".")[0] in banned:
                bad_imports += 1
    assert (float_lits, float_calls, bad_imports) == (0, 0, 0)
    return f"{float_lits}/{float_calls}/{bad_imports}"


# Exact Laurent polynomials in Z[t, t^{-1}] as dict[int, int]
def lp_clean(p: dict) -> dict:
    return {k: v for k, v in p.items() if v != 0}


def lp_add(a: dict, b: dict) -> dict:
    out = dict(a)
    for k, v in b.items():
        nv = out.get(k, 0) + v
        if nv == 0:
            out.pop(k, None)
        else:
            out[k] = nv
    return out


def lp_sub(a: dict, b: dict) -> dict:
    out = dict(a)
    for k, v in b.items():
        nv = out.get(k, 0) - v
        if nv == 0:
            out.pop(k, None)
        else:
            out[k] = nv
    return out


def lp_mul(a: dict, b: dict) -> dict:
    out = {}
    for k1, v1 in a.items():
        for k2, v2 in b.items():
            k = k1 + k2
            nv = out.get(k, 0) + v1 * v2
            if nv == 0:
                out.pop(k, None)
            else:
                out[k] = nv
    return out


def lp_conj(a: dict) -> dict:
    """t -> t^{-1} involution."""
    return {-k: v for k, v in a.items()}


def lp_tderiv(a: dict) -> dict:
    """Logarithmic derivative t * d/dt (corresponds to -i * d/ds on unit circle t = e^{is})."""
    return lp_clean({k: k * v for k, v in a.items()})


def lp_div_exact(num: dict, den: dict) -> dict:
    """Exact polynomial division in Z[t, t^{-1}] assuming den divides num."""
    if not num:
        return {}
    rem = dict(num)
    den_hi = max(den.keys())
    den_lc = den[den_hi]
    quot = {}
    for _ in range(200):
        if not rem:
            return lp_clean(quot)
        hi = max(rem.keys())
        lc = rem[hi]
        assert lc % den_lc == 0, f"Non-exact division: {lc} not divisible by {den_lc}"
        q_c = lc // den_lc
        q_d = hi - den_hi
        quot[q_d] = quot.get(q_d, 0) + q_c
        for dk, dv in den.items():
            rem[dk + q_d] = rem.get(dk + q_d, 0) - q_c * dv
            if rem[dk + q_d] == 0:
                del rem[dk + q_d]
    raise AssertionError("Division did not terminate")


def m_mul(A: list, B: list) -> list:
    return [
        [lp_add(lp_mul(A[i][0], B[0][j]), lp_mul(A[i][1], B[1][j])) for j in range(2)]
        for i in range(2)
    ]


def m_star(A: list) -> list:
    """Hermitian adjoint A(t^{-1})^T."""
    return [[lp_conj(A[j][i]) for j in range(2)] for i in range(2)]


def m_sub(A: list, B: list) -> list:
    return [[lp_sub(A[i][j], B[i][j]) for j in range(2)] for i in range(2)]


def m_det(A: list) -> dict:
    return lp_sub(lp_mul(A[0][0], A[1][1]), lp_mul(A[0][1], A[1][0]))


def m_tderiv(A: list) -> list:
    return [[lp_tderiv(A[i][j]) for j in range(2)] for i in range(2)]


def main() -> None:
    audit = ast_audit(__file__)
    Z0 = {}
    Z1 = {0: 1}
    Zt = {1: 1}
    Zmt = {1: -1}
    Zm1 = {0: -1}
    I2 = [[Z1, Z0], [Z0, Z1]]

    B1 = [[Zmt, Z1], [Z0, Z1]]
    B2 = [[Z1, Z0], [Zt, Zmt]]
    # Squier form S(t) = [[1 + t, -1], [-t, 1 + t]] and skew-Hermitian Omega(t) = (t^{-1} - 1) * S(t)
    # Wait: check Omega^*(t) = -Omega(t):
    # S^*(t) = [[1 + t^{-1}, -t^{-1}], [-1, 1 + t^{-1}]] = t^{-1} * S(t).
    # Multiply by (1 - t): ((1 - t) * S(t))^* = (1 - t^{-1}) * t^{-1} * S(t)... wait:
    # We want f(t^{-1}) * t^{-1} = -f(t)! Take f(t) = t - 1? Then f(t^{-1})*t^{-1} = t^{-2} - t^{-1} != -(t-1).
    # Take Omega(t) = t * (t^{-1} - 1) ... wait: f(t^{-1}) = -t * f(t) -> f(t) = 1 - t^{-1}?
    # Check: (1 - t^{-1}) at t^{-1} is (1 - t) = -t * (1 - t^{-1})! YES!!
    # So Omega(t) = (1 - t^{-1}) * S(t) satisfies Omega^*(t) = (1 - t) * t^{-1} * S(t) = -(1 - t^{-1}) * S(t) = -Omega(t)!!
    S = [[{0: 1, 1: 1}, Zm1], [Zmt, {0: 1, 1: 1}]]
    f_skew = {0: 1, -1: -1}  # 1 - t^{-1}
    Omega = [[lp_mul(f_skew, S[i][j]) for j in range(2)] for i in range(2)]

    # 1. Braid relation & Squier/Omega invariance & Omega skew-Hermiticity
    assert m_mul(m_mul(B1, B2), B1) == m_mul(m_mul(B2, B1), B2)
    assert m_mul(m_mul(m_star(B1), S), B1) == S
    assert m_mul(m_mul(m_star(B2), S), B2) == S
    assert m_mul(m_mul(m_star(B1), Omega), B1) == Omega
    assert m_mul(m_mul(m_star(B2), Omega), B2) == Omega
    neg_Omega = [[lp_sub(Z0, Omega[i][j]) for j in range(2)] for i in range(2)]
    assert m_star(Omega) == neg_Omega, "Omega must be skew-Hermitian!"

    # 2. Verify positive 3-braid knots: Alexander poly + Hermitian derivative identity
    # Differentiating M^*(t) Omega(t) M(t) = Omega(t) at M(omega) x = x gives:
    #   x^* ( (t M'^* Omega M + M^* Omega (t M')) ) x = 0?
    # Wait: t d/dt (M^*(t)) = - (t M')^*(t)! So on V_omega = ker(I - M):
    #   (Omega * (t M'))^* = (t M')^* * (-Omega) = - (t M')^* Omega.
    # Differentiating M^* Omega M = Omega using t d/dt:
    #   -(t M')^* Omega M + M^* (t Omega') M + M^* Omega (t M') = t Omega'.
    # On V_omega (M x = x, x^* M^* = x^*):
    #   -(t M')^* Omega + Omega (t M') = 0  ==>  (Omega * (t M'))^* = - Omega * (t M') (skew-Hermitian),
    # so with d/ds = i * t d/dt, Gamma = Omega * (dM/ds) = i * Omega * (t M') IS HERMITIAN!
    # We verify the EXACT algebraic identity M^*(t) * Omega(t) * (t M'(t)) - (t M'(t))^* * Omega(t) * M(t)
    #   = t Omega'(t) - M^*(t) * (t Omega'(t)) * M(t) IDENTICALLY in Z[t, t^{-1}] for ALL 10 braids!
    braids = [
        ("3_1 = (s1 s2)^2", [1, 2, 1, 2], {0: 1, 1: -1, 2: 1}),
        ("8_19 = (s1 s2)^4", [1, 2] * 4, {0: 1, 1: -1, 3: 1, 5: -1, 6: 1}),
        ("10_124 = (s1 s2)^5", [1, 2] * 5, {0: 1, 1: -1, 3: 1, 4: -1, 5: 1, 7: -1, 8: 1}),
        ("T(3,7) = (s1 s2)^7", [1, 2] * 7, None),
        ("s1^3 s2 s1 s2", [1, 1, 1, 2, 1, 2], None),
        ("s1^3 s2 s1^3 s2", [1, 1, 1, 2, 1, 1, 1, 2], None),
        ("(s1 s2)^3 s1 s2^3", [1, 2, 1, 2, 1, 2, 1, 2, 2, 2], None),
        ("(s1 s2)^3 s1^3 s2", [1, 2, 1, 2, 1, 2, 1, 1, 1, 2], None),
        ("(s1 s2)^3 s1^3 s2^3", [1, 2, 1, 2, 1, 2, 1, 1, 1, 2, 2, 2], None),
        ("(s1 s2)^3 s1^5 s2", [1, 2, 1, 2, 1, 2, 1, 1, 1, 1, 1, 2], None),
    ]
    cyc3 = {0: 1, 1: 1, 2: 1}  # 1 + t + t^2
    tOmega_p = m_tderiv(Omega)
    knot_records = []
    for name, word, expected_alex in braids:
        M = I2
        for g in word:
            M = m_mul(M, B1 if g == 1 else B2)
        # Check exact Omega invariance for full braid M
        assert m_mul(m_mul(m_star(M), Omega), M) == Omega
        # Check exact derivative Hermitian-projection identity in Z[t, t^{-1}]
        tMp = m_tderiv(M)
        lhs_der = m_sub(m_mul(m_mul(m_star(M), Omega), tMp), m_mul(m_mul(m_star(tMp), Omega), M))
        rhs_der = m_sub(tOmega_p, m_mul(m_mul(m_star(M), tOmega_p), M))
        assert lhs_der == rhs_der, f"Derivative identity failed for {name}"
        # Check Alexander polynomial division by 1 + t + t^2
        det_im = m_det(m_sub(I2, M))
        alex = lp_div_exact(det_im, cyc3)
        # Normalize so minimum degree is 0 and constant term is +1
        min_d = min(alex.keys())
        alex_norm = {k - min_d: v for k, v in alex.items()}
        if alex_norm[0] < 0:
            alex_norm = {k: -v for k, v in alex_norm.items()}
        # Check palindromic symmetry of knot Alexander polynomial
        deg = max(alex_norm.keys())
        for k, v in alex_norm.items():
            assert alex_norm.get(deg - k, 0) == v, f"Non-palindromic Alexander poly for {name}: {alex_norm}"
        # Check Delta_K(1) = +-1 (knot condition!)
        assert abs(sum(alex_norm.values())) == 1, f"Not a knot (Delta(1)!=+-1): {name}"
        if expected_alex is not None:
            assert alex_norm == expected_alex, f"Alexander mismatch for {name}: {alex_norm} != {expected_alex}"
        knot_records.append({"name": name, "len": len(word), "alex_deg": deg, "alex_neg1": sum(((-1) ** k) * v for k, v in alex_norm.items())})

    payload = {
        "paper": "arXiv:2612.02280",
        "author": "Koki Yanagida",
        "ast_audit": audit,
        "knots": knot_records,
    }
    canon = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    digest = hashlib.sha256(canon).hexdigest()[:16]
    print(f"AST_AUDIT: {audit}")
    print(f"BURAU_SQUIER: braid relation + S/Omega invariance + skew-Hermitian PASS")
    print(f"POSITIVE_3BRAIDS: {len(knot_records)}/10 exact Alexander & derivative-Hermitian audits PASS")
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
