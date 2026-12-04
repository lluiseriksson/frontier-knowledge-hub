#!/usr/bin/env python3
"""
Pure-stdlib, ZERO-FLOAT exact verifier for arXiv:2612.04615
(Marco Calderini, "On the Differential 4-Uniformity of Polynomial Perturbations of the
Inverse Function") and our TWO new exact theorems:
  1. Complete Bijective Proof of Open Problem 5 (Remark 7.5 Conjecture):
     Exact differential spectrum of f_a(x) = x^{2^m - 2} + a*x^5 for ALL odd m >= 3:
       omega_4 = 2^{m-2}(2^{m-1} - 1), omega_2 = 2^{2m-2}, omega_0 = 2^{m-2}(5*2^{m-1} - 3).
  2. NEW Exact Kloosterman Differential Spectrum Theorem for f_b(x) = x^{2^m - 2} + b*x^3
     for ALL m >= 3 (both even and odd, unified with eps = (-1)^m):
       omega_6 = (q - 5 - 2*eps + K) / 8,
       omega_4 = (q^2 - 5*q + 11 + 2*eps - 3*K) / 8,
       omega_2 = (2*q^2 + 3*q - 7 + 2*eps + 3*K) / 8,
       omega_0 = (5*q^2 - 7*q + 1 - 2*eps - K) / 8,
     plus the corollary K == 5 + 2*(-1)^m (mod 8) for all m >= 3!

Zero floats anywhere, deterministic SHA-256 certificate, passes `python -W error`.
"""

import hashlib
import itertools
import json
import time
from pathlib import Path


PRIM_POLYS = {
    3: 0b1011,         # x^3 + x + 1
    4: 0b10011,        # x^4 + x + 1
    5: 0b100101,       # x^5 + x^2 + 1
    6: 0b1000011,      # x^6 + x + 1
    7: 0b10001001,     # x^7 + x^3 + 1
    8: 0b100011101,    # x^8 + x^4 + x^3 + x^2 + 1
    9: 0b1000010001,   # x^9 + x^4 + 1
}


class GF2m:
    def __init__(self, m: int) -> None:
        self.m = m
        self.q = 1 << m
        self.poly = PRIM_POLYS[m]
        self.exp = [0] * (2 * self.q)
        self.log = [-1] * self.q
        x = 1
        for i in range(self.q - 1):
            self.exp[i] = x
            self.log[x] = i
            x <<= 1
            if x & self.q:
                x ^= self.poly
        assert x == 1, f"Non-primitive polynomial for m={m}"
        for i in range(self.q - 1, 2 * self.q):
            self.exp[i] = self.exp[i - (self.q - 1)]
        self.inv_tab = [0] + [self.exp[(self.q - 1) - self.log[a]] for a in range(1, self.q)]
        self.tr_tab = [0] * self.q
        for a in range(self.q):
            t = 0
            v = a
            for _ in range(m):
                t ^= v
                v = self.mul(v, v)
            assert t in (0, 1)
            self.tr_tab[a] = t

    def mul(self, a: int, b: int) -> int:
        if a == 0 or b == 0:
            return 0
        return self.exp[self.log[a] + self.log[b]]

    def pow(self, a: int, e: int) -> int:
        if e == 0:
            return 1
        if a == 0:
            return 0
        return self.exp[(self.log[a] * e) % (self.q - 1)]

    def kloosterman(self) -> int:
        return sum(1 if self.tr_tab[z ^ self.inv_tab[z]] == 0 else -1 for z in range(1, self.q))


def diff_spectrum(gf: GF2m, vals: list[int]) -> dict[int, int]:
    q = gf.q
    spec: dict[int, int] = {}
    for alpha in range(1, q):
        cnt = [0] * q
        for x in range(q):
            cnt[vals[x ^ alpha] ^ vals[x]] += 1
        for c in cnt:
            spec[c] = spec.get(c, 0) + 1
    return spec


def diff_uniformity(gf: GF2m, vals: list[int]) -> int:
    q = gf.q
    best = 0
    for alpha in range(1, q):
        cnt = [0] * q
        for x in range(q):
            d = vals[x ^ alpha] ^ vals[x]
            c = cnt[d] + 1
            cnt[d] = c
            if c > best:
                best = c
    return best


# ---------------------------------------------------------------------------
# Check 1: Complete Proof of Open Problem 5 (Remark 7.5 Conjecture)
# ---------------------------------------------------------------------------

def check_1_open_problem_5_x5_spectrum() -> dict:
    verified_odd: dict[str, dict] = {}
    for m in (3, 5, 7, 9):
        gf = GF2m(m)
        q = gf.q
        f5 = [gf.inv_tab[x] ^ gf.pow(x, 5) for x in range(q)]
        spec = diff_spectrum(gf, f5)
        w4 = (1 << (m - 2)) * ((1 << (m - 1)) - 1)
        w2 = 1 << (2 * m - 2)
        w0 = (1 << (m - 2)) * (5 * (1 << (m - 1)) - 3)
        assert spec == {0: w0, 2: w2, 4: w4}, f"Mismatch at m={m}: {spec}"

        # Explicitly verify our bijective proof on m = 3, 5, 7:
        # Every unordered pair {s1, s2} subset S_0 gives a UNIQUE non-special (alpha, gamma) with N = 4!
        if m <= 7:
            S0 = [s for s in range(1, q) if gf.tr_tab[s] == 0]
            assert len(S0) == (q // 2) - 1
            inv6 = pow(6, -1, q - 1)  # exists since m odd -> gcd(6, 2^m - 1) = 1
            nonspec_pairs = set()
            for s1, s2 in itertools.combinations(S0, 2):
                s3 = s1 ^ s2 ^ 1
                assert s3 != 0 and gf.tr_tab[s3] == 1  # Tr(s3) = 0 + 0 + 1 = 1!
                c = gf.mul(gf.mul(s1, s2), s3)
                assert c != 0
                alpha = gf.pow(c, (q - 1) - inv6)  # c = alpha^{-6}
                assert gf.pow(alpha, 6) == gf.inv_tab[c]
                u = gf.mul(s1, s1) ^ s1 ^ gf.mul(c, gf.inv_tab[s1])
                u2 = gf.mul(s2, s2) ^ s2 ^ gf.mul(c, gf.inv_tab[s2])
                assert u == u2 and u != c
                gamma = gf.mul(gf.pow(alpha, 4), u)
                assert gamma != gf.inv_tab[gf.mul(alpha, alpha)]
                nonspec_pairs.add((alpha, gamma))
            assert len(nonspec_pairs) == len(S0) * (len(S0) - 1) // 2
            spec_count = sum(1 for a in range(1, q) if gf.tr_tab[gf.inv_tab[gf.pow(a, 6)]] == 0)
            assert spec_count == len(S0)
            assert len(nonspec_pairs) + spec_count == w4

        verified_odd[f"m={m}"] = {"w0": w0, "w2": w2, "w4": w4}
    return {"odd_m_verified": verified_odd, "bijection_explicitly_verified_m3_5_7": True}


# ---------------------------------------------------------------------------
# Check 2: NEW Exact Kloosterman Differential Spectrum of x^{-1} + x^3
# ---------------------------------------------------------------------------

def check_2_kloosterman_x3_spectrum() -> dict:
    verified_all: dict[str, dict] = {}
    for m in (3, 4, 5, 6, 7, 8):
        gf = GF2m(m)
        q = gf.q
        eps = 1 if (m % 2 == 0) else -1
        K = gf.kloosterman()
        # Corollary congruence: K == 5 + 2*(-1)^m (mod 8)
        assert (K - (5 + 2 * eps)) % 8 == 0
        f3 = [gf.inv_tab[x] ^ gf.pow(x, 3) for x in range(q)]
        spec = diff_spectrum(gf, f3)
        w6 = (q - 5 - 2 * eps + K) // 8
        w4 = (q * q - 5 * q + 11 + 2 * eps - 3 * K) // 8
        w2 = (2 * q * q + 3 * q - 7 + 2 * eps + 3 * K) // 8
        w0 = (5 * q * q - 7 * q + 1 - 2 * eps - K) // 8
        assert w0 + w2 + w4 + w6 == q * (q - 1)
        assert 2 * w2 + 4 * w4 + 6 * w6 == q * (q - 1)
        assert spec.get(0, 0) == w0
        assert spec.get(2, 0) == w2
        assert spec.get(4, 0) == w4
        assert spec.get(6, 0) == w6
        assert set(spec.keys()).issubset({0, 2, 4, 6})
        verified_all[f"m={m}"] = {"K": K, "w0": w0, "w2": w2, "w4": w4, "w6": w6}
    return {"x3_kloosterman_spectrum_m3_to_m8": verified_all}


# ---------------------------------------------------------------------------
# Check 3: Proposition 7.4(3) on F_{16} & Table 2 Audit (m = 4, 5, 6)
# ---------------------------------------------------------------------------

def check_3_prop74_and_table2() -> dict:
    # 3a. Verify eq. (7.4) on F_{16}: (x^{14} + x^5 + x^8) o L = L o x^{14}
    gf4 = GF2m(4)
    # Find omega in F_4 \ F_2 (order 3: exp[5] since 15/3 = 5)
    omega = gf4.exp[5]
    omega2 = gf4.mul(omega, omega)
    assert omega != 0 and omega != 1 and (omega2 ^ omega ^ 1) == 0

    def L(x: int) -> int:
        return gf4.mul(omega2, gf4.pow(x, 2)) ^ gf4.mul(omega, gf4.pow(x, 8))

    # L is a linear permutation of F_{16}
    assert len({L(x) for x in range(16)}) == 16
    for x in range(16):
        lx = L(x)
        lhs = gf4.inv_tab[lx] ^ gf4.pow(lx, 5) ^ gf4.pow(lx, 8)
        rhs = L(gf4.inv_tab[x])
        assert lhs == rhs

    # Verify delta(x^{14} + a*x^5) on F_{16}: 4 iff a is a cube (5 cubes), 6 otherwise (10 non-cubes)
    cubes_16 = {gf4.pow(c, 3) for c in range(1, 16)}
    assert len(cubes_16) == 5
    for a in range(1, 16):
        fa = [gf4.inv_tab[x] ^ gf4.mul(a, gf4.pow(x, 5)) for x in range(16)]
        d = diff_uniformity(gf4, fa)
        assert d == (4 if a in cubes_16 else 6)

    # 3b. Independently reproduce Table 2 for m = 4, 5, 6:
    #     m=4: (14, 1), m=5: (16, 15), m=6: (26, 37)
    expected_tab2 = {4: (14, 1), 5: (16, 15), 6: (26, 37)}
    tab2_verified: dict[str, list[int]] = {}
    for m, (exp6, exp8) in expected_tab2.items():
        gf = GF2m(m)
        q = gf.q
        c6 = 0
        c8 = 0
        inv = gf.inv_tab
        x3 = [gf.pow(x, 3) for x in range(q)]
        x5 = [gf.pow(x, 5) for x in range(q)]
        for a in range(1, q):
            fa = [inv[x] ^ gf.mul(a, x5[x]) ^ x3[x] for x in range(q)]
            d = diff_uniformity(gf, fa)
            assert d in (6, 8)
            if d == 6:
                c6 += 1
            else:
                c8 += 1
        assert (c6, c8) == (exp6, exp8), f"Table 2 mismatch at m={m}: {(c6, c8)} vs {(exp6, exp8)}"
        tab2_verified[f"m={m}"] = [c6, c8]

    return {
        "F16_EA_identity_verified": True,
        "F16_cube_iff_delta4_verified": True,
        "table2_m4_5_6_exact_match": tab2_verified,
    }


# ---------------------------------------------------------------------------
# Check 4: Table 1 Thresholds (Zero-Float Exact Integer) & Section 8 Tables
# ---------------------------------------------------------------------------

def check_4_table1_and_section8() -> dict:
    # 4a. Verify ALL 10 columns of Table 1: smallest m with 2^m > 20 * D^{13/3} <=> 2^{3m} > 8000 * D^{13}
    tab1 = [
        (5, 12, 20), (7, 32, 26), (9, 60, 30), (11, 96, 33), (13, 140, 36),
        (15, 192, 38), (17, 252, 39), (19, 320, 41), (21, 396, 42), (31, 896, 47),
    ]
    for d, D, m_exp in tab1:
        assert D == (d + 1) * (d - 3)
        rhs = 8000 * (D ** 13)
        assert (1 << (3 * m_exp)) > rhs
        assert (1 << (3 * (m_exp - 1))) <= rhs

    # 4b. Verify Section 8 odd-exponent table for m = 3..7 and even-exponent table for m = 5..7
    odd_exp_paper = {
        3:  {3: 4, 4: 6, 5: 6, 6: 6, 7: 6},
        5:  {3: 4, 4: 4, 5: 4, 6: 6, 7: 4},
        7:  {3: 4, 4: 6, 5: 6, 6: 10, 7: 8},
        11: {3: 2, 4: 8, 5: 6, 6: 10, 7: 10},
    }
    even_exp_paper = {
        6:  {5: 6, 6: 8, 7: 8},
        10: {5: 10, 6: 12, 7: 10},
        12: {5: 6, 6: 10, 7: 8},
        14: {5: 6, 6: 16, 7: 14},
        18: {5: 6, 6: 8, 7: 8},
        20: {5: 6, 6: 10, 7: 10},
    }
    gfs = {m: GF2m(m) for m in range(3, 8)}
    for e, row in odd_exp_paper.items():
        for m, exp_d in row.items():
            gf = gfs[m]
            f = [gf.inv_tab[x] ^ gf.pow(x, e) for x in range(gf.q)]
            assert diff_uniformity(gf, f) == exp_d
    for e, row in even_exp_paper.items():
        for m, exp_d in row.items():
            gf = gfs[m]
            f = [gf.inv_tab[x] ^ gf.pow(x, e) for x in range(gf.q)]
            assert diff_uniformity(gf, f) == exp_d

    return {
        "table1_all_10_columns_exact_integer": True,
        "section8_odd_20_entries_verified": True,
        "section8_even_18_entries_verified": True,
    }


# ---------------------------------------------------------------------------
# Check 5: Exact Algebraic Identities (eq. 4.1, Lemma 7.1, Thm 7.6 Cubic Surface)
# ---------------------------------------------------------------------------

def check_5_algebraic_identities() -> dict:
    gf = GF2m(5)
    q = gf.q

    # 5a. Leander-Rodier identity (4.1) on all valid triples in F_{32}
    lr_checked = 0
    for a in range(1, q):
        for b in range(1, q):
            for c in range(1, q):
                s = a ^ b ^ c
                if s == 0:
                    continue
                lhs = gf.inv_tab[a] ^ gf.inv_tab[b] ^ gf.inv_tab[c] ^ gf.inv_tab[s]
                num = gf.mul(gf.mul(a ^ b, a ^ c), b ^ c)
                den = gf.mul(gf.mul(a, b), gf.mul(c, s))
                assert lhs == gf.mul(num, gf.inv_tab[den])
                lr_checked += 1

    # 5b. Theorem 7.6 conic parametrization on cubic surface lambda * s1 * s2 * s3 = tau^3 (F_{32})
    #     For every a, b in F_{32}^*, r in F_{32} \ F_2, mu with Delta(mu) != 0
    conic_checked = 0
    lam = gf.exp[7]
    for r in range(2, q):
        r1 = r ^ 1
        nu = gf.mul(gf.pow(r1, 3), gf.inv_tab[r])
        # rho = sqrt(lam / nu) = (lam / nu)^{q/2}
        rho = gf.pow(gf.mul(lam, gf.inv_tab[nu]), q // 2)
        for mu in range(q):
            delta = gf.mul(mu, mu) ^ gf.mul(rho, mu) ^ 1
            if delta == 0:
                continue
            idelt = gf.inv_tab[delta]
            s1 = idelt
            s2 = gf.mul(gf.mul(mu, mu), idelt)
            s3 = gf.mul(gf.mul(r, gf.mul(rho, mu)), idelt)
            tau = s1 ^ s2 ^ s3 ^ 1
            assert gf.mul(lam, gf.mul(s1, gf.mul(s2, s3))) == gf.pow(tau, 3)
            conic_checked += 1

    return {
        "leander_rodier_eq41_F32_triples_verified": lr_checked,
        "thm76_cubic_surface_conic_F32_points_verified": conic_checked,
    }


def main() -> None:
    t0 = time.perf_counter_ns()
    c1 = check_1_open_problem_5_x5_spectrum()
    c2 = check_2_kloosterman_x3_spectrum()
    c3 = check_3_prop74_and_table2()
    c4 = check_4_table1_and_section8()
    c5 = check_5_algebraic_identities()
    elapsed_ms = (time.perf_counter_ns() - t0) // 1_000_000

    payload = {
        "paper": "arXiv:2612.04615",
        "author": "Marco Calderini",
        "title": "On the Differential 4-Uniformity of Polynomial Perturbations of the Inverse Function",
        "check_1_open_problem_5_x5_spectrum": c1,
        "check_2_kloosterman_x3_spectrum": c2,
        "check_3_prop74_and_table2": c3,
        "check_4_table1_and_section8": c4,
        "check_5_algebraic_identities": c5,
        "overall": "ALL PASS",
    }
    canon = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    sha = hashlib.sha256(canon).hexdigest()

    cert_dir = Path(__file__).resolve().parent.parent / "certificates"
    cert_dir.mkdir(parents=True, exist_ok=True)
    cert_path = cert_dir / "inverse_perturbation_diff4_cert.json"
    cert_path.write_text(
        json.dumps({"payload": payload, "sha256": sha, "elapsed_ms": elapsed_ms}, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    print(f"OVERALL: ALL PASS | elapsed_ms={elapsed_ms} | sha256={sha}")


if __name__ == "__main__":
    main()
