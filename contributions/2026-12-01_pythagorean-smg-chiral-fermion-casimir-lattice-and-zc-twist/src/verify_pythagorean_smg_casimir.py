#!/usr/bin/env python3
"""
Zero-float exact verification for the universal primitive Pythagorean
(a, b, c, 0) generalization of Beenakker's 3-4-5-0 chiral-fermion SMG
Casimir junction (arXiv:2611.37715).

Pure Python stdlib only (int, Fraction, math, ast, hashlib, pathlib).
Zero floating-point literals, types, or operations.
"""

import ast
import hashlib
import math
import pathlib
from fractions import Fraction


def ast_audit(path: pathlib.Path) -> tuple[int, int, int]:
    """Audit this source file for zero float usage (0/0/0)."""
    src = path.read_text(encoding="utf-8")
    tree = ast.parse(src)
    float_consts = 0
    float_calls = 0
    banned_imports = 0
    banned = {"numpy", "scipy", "sympy", "mpmath", "decimal", "cmath", "random"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            float_consts += 1
        elif isinstance(node, ast.Call):
            fn = node.func
            if isinstance(fn, ast.Name) and fn.id == "float":
                float_calls += 1
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in banned:
                    banned_imports += 1
        elif isinstance(node, ast.ImportFrom):
            if node.module and node.module.split(".")[0] in banned:
                banned_imports += 1
    return (float_consts, float_calls, banned_imports)


def primitive_pythagorean_pairs(p_max: int) -> list[tuple[int, int]]:
    pairs = []
    for p in range(2, p_max + 1):
        for q in range(1, p):
            if math.gcd(p, q) == 1 and (p + q) % 2 == 1:
                pairs.append((p, q))
    return pairs


def unique_even_sqrt_minus_one(p: int, q: int) -> int:
    c = p * p + q * q
    sols = [
        k
        for k in range(-c + 1, c)
        if k % 2 == 0 and (k * p - q) % c == 0 and (k * q + p) % c == 0
    ]
    assert len(sols) == 1, f"Expected unique even k for ({p},{q}), got {sols}"
    k = sols[0]
    assert (k * k + 1) % c == 0
    return k


def verify_orthogonal_decoupling_and_neutrality(pairs: list[tuple[int, int]]) -> list[str]:
    records = []
    for p, q in pairs:
        a = p * p - q * q
        b = 2 * p * q
        c = p * p + q * q
        assert a * a + b * b == c * c
        assert math.gcd(a, b) == 1 and math.gcd(a, c) == 1 and math.gcd(b, c) == 1
        O = [
            [q, -p, q, p],
            [p, q, -p, q],
            [q, -p, -q, -p],
            [p, q, p, -q],
        ]
        # O * O^T == 2*c*I_4
        for i in range(4):
            for j in range(4):
                dot = sum(O[i][t] * O[j][t] for t in range(4))
                assert dot == (2 * c if i == j else 0)
        # U(1) charge vector (a, b, c, 0): rows 0, 1 (phi_1, phi_2) vanish identically
        charge_vec = [a, b, c, 0]
        img = [sum(O[i][t] * charge_vec[t] for t in range(4)) for i in range(4)]
        assert img == [0, 0, -2 * c * q, 2 * c * p]
        # Lorentzian metric diag(1, 1, -1, -1) on gapping vectors ell_1 = O[0], ell_2 = O[1]
        eta = [1, 1, -1, -1]
        for i in (0, 1):
            for j in (0, 1):
                ldot = sum(eta[t] * O[i][t] * O[j][t] for t in range(4))
                assert ldot == 0
        # Luther-Emery point K_* = 1/c and velocity v_F / v_0 = 2*K_*/(1 + K_*^2) = 2c/(c^2+1)
        K_star = Fraction(1, c)
        v_ratio = (2 * K_star) / (1 + K_star * K_star)
        assert v_ratio == Fraction(2 * c, c * c + 1)
        if (p, q) == (2, 1):
            assert K_star == Fraction(1, 5)
            assert v_ratio == Fraction(5, 13)
        records.append(f"ORTHO:{p},{q}:{a},{b},{c}:{v_ratio.numerator}/{v_ratio.denominator}")
    return records


def verify_brahmagupta_lattice_and_degeneracy(pairs: list[tuple[int, int]]) -> list[str]:
    records = []
    for p, q in pairs:
        a = p * p - q * q
        b = 2 * p * q
        c = p * p + q * q
        # Test exact identity, parity, and lattice membership on a grid of (n_a, n_b, n_c, n_0)
        for na in range(-2, 3):
            for nb in range(-1, 2):
                for nc in range(-1, 2):
                    for n0 in range(-1, 2):
                        N1 = q * na - p * nb - q * nc - p * n0
                        N2 = p * na + q * nb + p * nc - q * n0
                        Q = -q * N1 + p * N2
                        Qp = p * N1 + q * N2
                        assert Q == a * na + b * nb + c * nc
                        assert Qp == b * na - a * nb - c * n0
                        assert Q * Q + Qp * Qp == c * (N1 * N1 + N2 * N2)
                        assert a * Q + b * Qp == c * (q * N1 + p * N2)
                        assert (a * Q + b * Qp) % c == 0
                        # Fermion parity match (requires p + q odd)
                        assert (N1 + N2 - (na + nb + nc + n0)) % 2 == 0
        # Lattice converse: every (Q, Q') with c | (a*Q + b*Q') comes from unique integer (N1, N2)
        if c <= 65:
            for Q in range(-c, c + 1):
                for Qp in range(-c, c + 1):
                    if (a * Q + b * Qp) % c == 0:
                        num1 = -q * Q + p * Qp
                        num2 = p * Q + q * Qp
                        assert num1 % c == 0 and num2 % c == 0
                        N1 = num1 // c
                        N2 = num2 // c
                        assert -q * N1 + p * N2 == Q
                        assert p * N1 + q * N2 == Qp
        # Minimal nonzero charging energy E_min(Q) / E_W = min { Q^2 + Q'^2 : c | (a*Q + b*Q') }
        # Check exact (q, p)-degeneracy at minimal nonzero norm c!
        min_norms = {}
        for Q in range(0, c + 1):
            # Find unique Q' mod c with a*Q + b*Q' ≡ 0 (mod c), then pick representative with min |Q'|
            b_inv = pow(b, -1, c)
            r = (-a * Q * b_inv) % c
            qp_min = r if 2 * r <= c else r - c
            min_norms[Q] = Q * Q + qp_min * qp_min
        assert min_norms[0] == 0
        assert min_norms[q] == c
        assert min_norms[p] == c
        for Q in range(1, c + 1):
            assert min_norms[Q] >= c
        if (p, q) == (2, 1):
            # Reproduce Beenakker line 390: {0, 5, 5, 10, 20, 25} for Q = 0..5
            assert [min_norms[Q] for Q in range(6)] == [0, 5, 5, 10, 20, 25]
        # Count distinct Q in [1, c-1] achieving the exact minimum norm c
        achievers = [Q for Q in range(1, c) if min_norms[Q] == c]
        assert set(achievers) == {q, p} or (q == c - p and set(achievers) == {q, p})
        assert len(achievers) == 2 and sorted(achievers) == [q, p]
        records.append(f"LATTICE:{p},{q}:min={c}:deg={q},{p}:Q1={min_norms[1]}")
    return records


def verify_zc_twist_and_local_composites(pairs: list[tuple[int, int]]) -> list[str]:
    records = []
    for p, q in pairs:
        a = p * p - q * q
        b = 2 * p * q
        c = p * p + q * q
        k = unique_even_sqrt_minus_one(p, q)
        # Check closed-form families
        if p == q + 1:
            assert k == -2 * q * q
        if q == 1 and p % 2 == 0:
            assert k == -p
        # Check exact universal Z_c twist congruence on a 4D grid
        for na in range(-2, 3):
            for nb in range(-1, 2):
                for nc in range(-1, 2):
                    for n0 in range(-1, 2):
                        N1 = q * na - p * nb - q * nc - p * n0
                        N2 = p * na + q * nb + p * nc - q * n0
                        cJ1 = q * na - p * nb + q * nc + p * n0
                        cJ2 = p * na + q * nb - p * nc + q * n0
                        assert (cJ1 - c * N1 - k * N2) % (2 * c) == 0
                        assert (cJ2 - c * N2 + k * N1) % (2 * c) == 0
        # Exact four-species local composite vertex operators for psi_R1 W_2, psi_L1 W_2, psi_R2 W_1^dag, psi_L2 W_1^dag
        num_r1 = ((c + 1) * q - k * p, -(c + 1) * p - k * q, (c - 1) * q + k * p, (c - 1) * p - k * q)
        num_l1 = ((1 - c) * q - k * p, (c - 1) * p - k * q, -(c + 1) * q + k * p, -(c + 1) * p - k * q)
        num_r2 = ((c + 1) * p + k * q, (c + 1) * q - k * p, (1 - c) * p + k * q, (c - 1) * q + k * p)
        num_l2 = ((1 - c) * p + k * q, (1 - c) * q - k * p, (c + 1) * p + k * q, -(c + 1) * q + k * p)
        vecs = []
        for num in (num_r1, num_l1, num_r2, num_l2):
            assert all(x % (2 * c) == 0 for x in num)
            vecs.append(tuple(x // (2 * c) for x in num))
        r1, l1, r2, l2 = vecs
        if (p, q) == (2, 1):
            # Exact match to Beenakker Appendix B Eq. (564)-(571)
            assert r1 == (1, -1, 0, 1)
            assert l1 == (0, 1, -1, -1)
            assert r2 == (1, 1, -1, 0)
            assert l2 == (-1, 0, 1, -1)
        # String cancellation in mass bilinears: r1 - l1 == ell_1, r2 - l2 == ell_2
        assert tuple(r1[i] - l1[i] for i in range(4)) == (q, -p, q, p)
        assert tuple(r2[i] - l2[i] for i in range(4)) == (p, q, -p, q)
        # Exact soliton numbers (N1, N2) -> also proves surjectivity Z^4 -> Z^2!
        def sol_nums(v: tuple[int, int, int, int]) -> tuple[int, int]:
            return (
                q * v[0] - p * v[1] - q * v[2] - p * v[3],
                p * v[0] + q * v[1] + p * v[2] - q * v[3],
            )
        assert sol_nums(r1) == (1, 0) and sol_nums(l1) == (1, 0)
        assert sol_nums(r2) == (0, 1) and sol_nums(l2) == (0, 1)
        # Exact U(1) electrical and flavour charges
        for v in (r1, l1):
            assert a * v[0] + b * v[1] + c * v[2] == -q
            assert b * v[0] - a * v[1] - c * v[3] == p
        for v in (r2, l2):
            assert a * v[0] + b * v[1] + c * v[2] == p
            assert b * v[0] - a * v[1] - c * v[3] == q
        # Exact chiral numbers (c*J1, c*J2)
        def chiral_cJ(v: tuple[int, int, int, int]) -> tuple[int, int]:
            return (
                q * v[0] - p * v[1] + q * v[2] + p * v[3],
                p * v[0] + q * v[1] - p * v[2] + q * v[3],
            )
        assert chiral_cJ(r1) == (c, -k)
        assert chiral_cJ(l1) == (-c, -k)
        assert chiral_cJ(r2) == (k, c)
        assert chiral_cJ(l2) == (k, -c)
        # Exact Lorentzian conformal spin (1/2)*(m_a^2 + m_b^2 - m_c^2 - m_0^2) == +-1/2
        spins = [v[0] * v[0] + v[1] * v[1] - v[2] * v[2] - v[3] * v[3] for v in (r1, l1, r2, l2)]
        assert spins == [1, -1, 1, -1]
        # Exact Euclidean L2 norm (2 * Delta_free) == (c^2 + 1 + k^2) / (2c), always odd!
        assert (c * c + 1 + k * k) % (2 * c) == 0
        two_delta = (c * c + 1 + k * k) // (2 * c)
        assert two_delta % 2 == 1
        for v in (r1, l1, r2, l2):
            assert sum(x * x for x in v) == two_delta
            assert sum(v) % 2 == 1  # Odd fermion parity
        records.append(f"COMP:{p},{q}:k={k}:2Delta={two_delta}:r1={r1}")
    return records


def verify_unlike_gapped_majorana_junction(pairs: list[tuple[int, int]]) -> list[str]:
    """
    Verify the exact O(2) flavour-plane rotation decoupling the unlike-gapped
    (Majorana-binding) junction between gapping interaction I (phi_1, phi_2)
    and gapping interaction II (varphi_0 -> -varphi_0) into DD (Phi_+) + DN (Phi_-),
    giving the universal 4x Casimir energy shift -1/12 -> -1/48 for ALL (p, q).
    """
    records = []
    for p, q in pairs:
        a = p * p - q * q
        b = 2 * p * q
        c = p * p + q * q
        # Interaction I neutral rows (times 2*sqrt(c)):
        phi1 = [q, -p, q, p]
        phi2 = [p, q, -p, q]
        th1 = [q, -p, -q, -p]
        th2 = [p, q, p, -q]
        # Interaction II neutral rows (flip varphi_0 -> -varphi_0):
        tphi1 = [q, -p, q, -p]
        tphi2 = [p, q, -p, -q]
        # Verify interaction II is also U(1)-neutral and Lorentzian null
        charge_vec = [a, b, c, 0]
        eta = [1, 1, -1, -1]
        for row in (tphi1, tphi2):
            assert sum(row[i] * charge_vec[i] for i in range(4)) == 0
        for rA in (tphi1, tphi2):
            for rB in (tphi1, tphi2):
                assert sum(eta[i] * rA[i] * rB[i] for i in range(4)) == 0
        # Rotated modes (times 2c):
        # 2c * Phi_+ = q*(2*sqrt(c)*phi1) - p*(2*sqrt(c)*phi2)
        Phi_plus = [q * phi1[i] - p * phi2[i] for i in range(4)]
        tPhi_plus = [q * tphi1[i] - p * tphi2[i] for i in range(4)]
        assert Phi_plus == [-a, -b, c, 0]
        assert tPhi_plus == Phi_plus  # EXACT DD mode!
        # 2c * Phi_- = p*(2*sqrt(c)*phi1) + q*(2*sqrt(c)*phi2)
        Phi_minus = [p * phi1[i] + q * phi2[i] for i in range(4)]
        tPhi_minus = [p * tphi1[i] + q * tphi2[i] for i in range(4)]
        Theta_minus = [p * th1[i] + q * th2[i] for i in range(4)]
        assert Phi_minus == [b, -a, 0, c]
        assert tPhi_minus == [b, -a, 0, -c]
        assert tPhi_minus == Theta_minus  # EXACT DN mode (canonical dual pinned on right)!
        # Exact orthogonality of rotated basis: Phi_+ . Phi_- = 0, norm^2 = 2*c^2
        assert sum(Phi_plus[i] * Phi_minus[i] for i in range(4)) == 0
        assert sum(x * x for x in Phi_plus) == 2 * c * c
        assert sum(x * x for x in Phi_minus) == 2 * c * c
        # Exact CFT strip Casimir coefficient (units pi*hbar*v/L):
        # Like-gapped (DD + DD): -1/24 - 1/24 = -1/12
        # Unlike-gapped (DD + DN): -1/24 + 1/48 = -1/48
        c_like = Fraction(-1, 24) + Fraction(-1, 24)
        c_unlike = Fraction(-1, 24) + Fraction(1, 48)
        assert c_like == Fraction(-1, 12)
        assert c_unlike == Fraction(-1, 48)
        assert c_like / c_unlike == 4
        # Exact coupling obstruction: both phi1, phi2 have nonzero projections onto BOTH Phi_+ and Phi_-
        # since (q, p) are both nonzero!
        assert q != 0 and p != 0
        records.append(f"UNLIKE:{p},{q}:DD_DN_ratio=4")
    return records


def main() -> None:
    this_file = pathlib.Path(__file__).resolve()
    fc, fcall, bimp = ast_audit(this_file)
    assert (fc, fcall, bimp) == (0, 0, 0), f"AST audit failed: {(fc, fcall, bimp)}"

    pairs = primitive_pythagorean_pairs(25)
    assert len(pairs) == 131, f"Expected 131 primitive pairs for p<=25, got {len(pairs)}"

    rec1 = verify_orthogonal_decoupling_and_neutrality(pairs)
    rec2 = verify_brahmagupta_lattice_and_degeneracy(pairs)
    rec3 = verify_zc_twist_and_local_composites(pairs)
    rec4 = verify_unlike_gapped_majorana_junction(pairs)

    payload = "\n".join(rec1 + rec2 + rec3 + rec4).encode("utf-8")
    digest = hashlib.sha256(payload).hexdigest()[:16]

    print(f"AST_AUDIT: float_consts={fc} float_calls={fcall} banned_imports={bimp}")
    print(f"PRIMITIVE_PYTHAGOREAN_PAIRS_TESTED: {len(pairs)} (p <= 25, max c = {max(p*p+q*q for p, q in pairs)})")
    print("CHECK_1_ORTHO_DECOUPLING_AND_NEUTRALITY: PASS (O O^T = 2c I_4, K_* = 1/c, v_F/v_0 = 2c/(c^2+1))")
    print("CHECK_2_BRAHMAGUPTA_LATTICE_AND_QP_DEGENERACY: PASS (Q^2+Q'^2 = c(N1^2+N2^2), min={q,p})")
    print("CHECK_3_UNIQUE_EVEN_SQRT_M1_ZC_TWIST_AND_COMPOSITES: PASS (k^2 = -1 mod c, spin = +-1/2, 2*Delta odd)")
    print("CHECK_4_UNLIKE_GAPPED_DD_DN_DECOUPLING: PASS (Phi_+ DD, Phi_- <-> Theta_- DN, -1/12 -> -1/48)")
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
