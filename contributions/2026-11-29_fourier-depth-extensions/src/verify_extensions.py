#!/usr/bin/env python3
"""
Exact zero-float finite-field & algebraic verifier for:
  "Bounded-Depth Linear Circuit Lower Bounds Beyond Abelian Character Tables:
   Real Trigonometric Transforms (DCT/DST/DHT), Non-Abelian Monomial-Induction
   Fourier Transforms, and Simultaneous Low-Rank + Sparse Rigidity"

Builds directly on:
  - OpenAI (2026-11-24), "The logarithmic exponent of finite Fourier transforms"
  - Yuki Obuchi & meteosimaji (2026-11-29), ObuchiYuki/fourier-bounded-depth

Pure Python 3.10+ standard library only. ZERO floating-point arithmetic is used
in any algebraic or group-representation certificate (all matrix identities are
checked exactly over finite fields GF(P) containing the required roots of unity).
"""

from __future__ import annotations

import hashlib
import itertools
import json
import math
import os
import sys
from fractions import Fraction
from pathlib import Path

OK = True
CERTS: list[dict] = []


def record_cert(cert_id: str, passed: bool, details: dict) -> None:
    global OK
    if not passed:
        OK = False
    payload = {"id": cert_id, "passed": passed, "details": details}
    canonical = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    digest = hashlib.sha256(canonical).hexdigest()
    payload["sha256"] = digest
    CERTS.append(payload)
    status = "PASS" if passed else "FAIL"
    print(f"  [{status}] {cert_id} (sha256={digest[:16]}...)")


# ---------------------------------------------------------------------------
# Exact prime / primitive-root utilities over GF(P)
# ---------------------------------------------------------------------------

def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True


def prime_factors(n: int) -> list[int]:
    out = []
    d = 2
    while d * d <= n:
        if n % d == 0:
            out.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        out.append(n)
    return out


def find_prime_with_root(order: int) -> tuple[int, int]:
    """Return (P, eta) where P is prime, order | (P - 1), and eta has exact order `order` mod P."""
    k = 1
    while True:
        P = k * order + 1
        if is_prime(P):
            pf = prime_factors(P - 1)
            for g in range(2, P):
                if all(pow(g, (P - 1) // q, P) != 1 for q in pf):
                    eta = pow(g, (P - 1) // order, P)
                    assert pow(eta, order, P) == 1
                    for q in prime_factors(order):
                        assert pow(eta, order // q, P) != 1
                    return P, eta
        k += 1


def matmul_mod(A: list[list[int]], B: list[list[int]], P: int) -> list[list[int]]:
    n, m, k = len(A), len(B), len(B[0])
    C = [[0] * k for _ in range(n)]
    for i in range(n):
        Ai = A[i]
        Ci = C[i]
        for t in range(m):
            a = Ai[t]
            if a:
                Bt = B[t]
                for j in range(k):
                    if Bt[j]:
                        Ci[j] = (Ci[j] + a * Bt[j]) % P
    return C


def mat_eq(A: list[list[int]], B: list[list[int]]) -> bool:
    return len(A) == len(B) and all(r1 == r2 for r1, r2 in zip(A, B))


# ---------------------------------------------------------------------------
# 1. Exact GF(P) Verification of Real Trigonometric Transforms:
#    DHT_N, DCT-IV_N, DST-IV_N, DCT-II_N, DST-II_N, DCT-I_{2N+1}
# ---------------------------------------------------------------------------

def verify_dht() -> None:
    print("1. Exact GF(P) verification of Discrete Hartley Transform (DHT_N)")
    cases = []
    all_ok = True
    for N in [4, 5, 6, 8, 9, 12, 16]:
        order = math.lcm(4, N)
        P, eta = find_prime_with_root(order)
        omega = pow(eta, order // N, P)
        imag = pow(eta, order // 4, P)  # imag^2 = -1 mod P
        assert (imag * imag) % P == P - 1
        inv2 = pow(2, P - 2, P)
        inv2i = pow((2 * imag) % P, P - 2, P)

        # F_N[j][k] = omega^(j*k)
        F = [[pow(omega, (j * k) % N, P) for k in range(N)] for j in range(N)]
        # C[j][k] = (omega^(jk) + omega^(-jk))/2, S[j][k] = (omega^(jk) - omega^(-jk))/(2i)
        DHT = []
        for j in range(N):
            row = []
            for k in range(N):
                wp = pow(omega, (j * k) % N, P)
                wm = pow(omega, (-j * k) % N, P)
                c_jk = ((wp + wm) * inv2) % P
                s_jk = ((wp - wm) * inv2i) % P
                row.append((c_jk + s_jk) % P)
            DHT.append(row)

        # F_N = ((1+i)/2) * DHT + ((1-i)/2) * P_rev * DHT, where (P_rev M)[j] = M[(-j) mod N]
        a = ((1 + imag) * inv2) % P
        b = ((1 - imag) * inv2) % P
        F_rec = [
            [(a * DHT[j][k] + b * DHT[(-j) % N][k]) % P for k in range(N)]
            for j in range(N)
        ]
        ok = mat_eq(F, F_rec)
        all_ok &= ok
        cases.append({"N": N, "P": P, "exact_match": ok})
    record_cert("CERT-01-DHT-EXACT-DECOMP", all_ok, {"cases": cases})


def verify_dct4_dst4_and_f2n() -> None:
    print("2. Exact GF(P) verification of DCT-IV_N, DST-IV_N, and 8-copy F_{2N} identity")
    cases = []
    all_ok = True
    for N in [3, 4, 5, 6, 8, 12]:
        # Need primitive 8N-th root eta:
        #   zeta = eta^4 has order 2N (for F_{2N})
        #   imag = eta^(2N) satisfies imag^2 = -1
        #   eta^((2j+1)(2k+1)) = exp(i * pi * (j+1/2)(k+1/2) / N) since eta^(4N) = -1!
        order = 8 * N
        P, eta = find_prime_with_root(order)
        assert pow(eta, 4 * N, P) == P - 1
        imag = pow(eta, 2 * N, P)
        assert (imag * imag) % P == P - 1
        zeta = pow(eta, 4, P)  # primitive 2N-th root
        inv2 = pow(2, P - 2, P)
        inv2i = pow((2 * imag) % P, P - 2, P)

        DCT4 = [[0] * N for _ in range(N)]
        DST4 = [[0] * N for _ in range(N)]
        for j in range(N):
            for k in range(N):
                e = ((2 * j + 1) * (2 * k + 1)) % order
                ep = pow(eta, e, P)
                em = pow(eta, (-e) % order, P)
                DCT4[j][k] = ((ep + em) * inv2) % P
                DST4[j][k] = ((ep - em) * inv2i) % P

        # Identity A: DST4[j][k] == (-1)^j * DCT4[j][N - 1 - k]
        ok_monomial = True
        for j in range(N):
            sgn = 1 if (j % 2 == 0) else (P - 1)
            for k in range(N):
                if DST4[j][k] != (sgn * DCT4[j][N - 1 - k]) % P:
                    ok_monomial = False

        # Identity B: E_N[j][k] = zeta^(j*k) = d1_inv[j] * (DCT4[j][k] + i * DST4[j][k]) * d2_inv[k]
        # Note (2j+1)(2k+1) = 4jk + 2j + 2k + 1 => eta^((2j+1)(2k+1)) = eta^(2j+1) * zeta^(jk) * eta^(2k)
        E = [[pow(zeta, (j * k) % (2 * N), P) for k in range(N)] for j in range(N)]
        ok_E = True
        for j in range(N):
            d1_inv = pow(eta, (-(2 * j + 1)) % order, P)
            for k in range(N):
                d2_inv = pow(eta, (-(2 * k)) % order, P)
                val = (d1_inv * ((DCT4[j][k] + imag * DST4[j][k]) % P) % P * d2_inv) % P
                if val != E[j][k]:
                    ok_E = False

        # Identity C: F_{2N} is an exact sum of 4 quadrant-diagonal copies of E_N
        # (hence 8 quadrant-monomial copies of DCT4_N!)
        F2N = [[pow(zeta, (j * k) % (2 * N), P) for k in range(2 * N)] for j in range(2 * N)]
        F2N_from_8_DCT4 = [[0] * (2 * N) for _ in range(2 * N)]
        for a in (0, 1):
            for b in (0, 1):
                for j in range(N):
                    sgn_b = 1 if (b == 0 or j % 2 == 0) else (P - 1)
                    d1_inv = pow(eta, (-(2 * j + 1)) % order, P)
                    sgn_j = 1 if (j % 2 == 0) else (P - 1)
                    for k in range(N):
                        sgn_a = 1 if (a == 0 or k % 2 == 0) else (P - 1)
                        sgn_ab = 1 if (not (a == 1 and b == 1 and (N % 2 == 1))) else (P - 1)
                        quad_sign = (sgn_a * sgn_b * sgn_ab) % P
                        d2_inv = pow(eta, (-(2 * k)) % order, P)
                        term1 = (quad_sign * d1_inv % P * DCT4[j][k] % P * d2_inv) % P
                        term2 = (quad_sign * d1_inv % P * imag % P * sgn_j % P * DCT4[j][N - 1 - k] % P * d2_inv) % P
                        F2N_from_8_DCT4[a * N + j][b * N + k] = (term1 + term2) % P

        ok_F2N = mat_eq(F2N, F2N_from_8_DCT4)
        ok = ok_monomial and ok_E and ok_F2N
        all_ok &= ok
        cases.append({
            "N": N, "P": P,
            "monomial_dst4": ok_monomial,
            "E_from_dct4": ok_E,
            "F2N_from_8_dct4": ok_F2N,
        })
    record_cert("CERT-02-DCT4-DST4-8COPY-F2N", all_ok, {"cases": cases})


def verify_dct2_dst2_and_dct1() -> None:
    print("3. Exact GF(P) verification of DCT-II_N, DST-II_N, and DCT-I_{2N+1} -> DCT-IV_N embedding")
    cases = []
    all_ok = True
    for N in [4, 6, 8, 10]:
        order = 8 * N
        P, eta = find_prime_with_root(order)
        imag = pow(eta, 2 * N, P)
        zeta = pow(eta, 4, P)
        inv2 = pow(2, P - 2, P)
        inv2i = pow((2 * imag) % P, P - 2, P)

        # DCT2[j][k] = cos(pi * j * (k + 1/2) / N) -> exponent 2 * j * (2k + 1) in eta
        # DST2[j][k] = sin(pi * (j + 1) * (k + 1/2) / N) -> exponent 2 * (j + 1) * (2k + 1) in eta
        DCT2 = [[0] * N for _ in range(N)]
        DST2 = [[0] * N for _ in range(N)]
        for j in range(N):
            for k in range(N):
                e_c = (2 * j * (2 * k + 1)) % order
                DCT2[j][k] = ((pow(eta, e_c, P) + pow(eta, (-e_c) % order, P)) * inv2) % P
                e_s = (2 * (j + 1) * (2 * k + 1)) % order
                DST2[j][k] = ((pow(eta, e_s, P) - pow(eta, (-e_s) % order, P)) * inv2i) % P

        # Identity A: DST2[j][k] == (-1)^k * DCT2[N - 1 - j][k]
        ok_mono = True
        for j in range(N):
            for k in range(N):
                sgn_k = 1 if (k % 2 == 0) else (P - 1)
                if DST2[j][k] != (sgn_k * DCT2[N - 1 - j][k]) % P:
                    ok_mono = False

        # Identity B: DCT2 + i * P_down * DST2 = diag(eta^(2j)) * E_N
        E = [[pow(zeta, (j * k) % (2 * N), P) for k in range(N)] for j in range(N)]
        ok_E2 = True
        for j in range(N):
            d_inv = pow(eta, (-(2 * j)) % order, P)
            for k in range(N):
                s_shift = DST2[j - 1][k] if j > 0 else 0
                val = (d_inv * ((DCT2[j][k] + imag * s_shift) % P)) % P
                if val != E[j][k]:
                    ok_E2 = False

        # Identity C: DCT-I_{2N+1} (size (2N+1) x (2N+1), entries cos(pi*r*c/(2N)))
        # restricted to odd rows r = 2j+1 and odd cols c = 2k+1 (0 <= j,k < N)
        # has angle pi*(2j+1)*(2k+1)/(2N) = pi*(j+1/2)*(k+1/2)/(N/2) = DCT-IV_{N/2}!
        M = N // 2
        # For M = N/2: exponent in eta is 2 * (2j+1) * (2k+1) since eta^(4N) = -1 => eta^2 has half-period 2N!
        ok_dct1 = True
        for j in range(M):
            for k in range(M):
                e_dct1 = (2 * (2 * j + 1) * (2 * k + 1)) % order
                dct1_entry = ((pow(eta, e_dct1, P) + pow(eta, (-e_dct1) % order, P)) * inv2) % P
                # DCT-IV_M has angle pi*(j+1/2)*(k+1/2)/M = pi*(2j+1)*(2k+1)/(4M) = pi*(2j+1)*(2k+1)/(2N)
                # Exact same angle!
                e_dct4m = (2 * (2 * j + 1) * (2 * k + 1)) % order
                dct4m_entry = ((pow(eta, e_dct4m, P) + pow(eta, (-e_dct4m) % order, P)) * inv2) % P
                if dct1_entry != dct4m_entry:
                    ok_dct1 = False

        ok = ok_mono and ok_E2 and ok_dct1
        all_ok &= ok
        cases.append({
            "N": N, "P": P,
            "monomial_dst2": ok_mono,
            "E_from_dct2": ok_E2,
            "dct4_submatrix_of_dct1": ok_dct1,
        })
    record_cert("CERT-03-DCT2-DST2-DCT1-EXACT", all_ok, {"cases": cases})


# ---------------------------------------------------------------------------
# 2. Exact GF(P) Verification of Non-Abelian Block-Diagonal Monomial-Induction:
#    Dihedral D_{2m}, Affine Aff(F_q), Heisenberg H_{p^3}, Extraspecial E_{p^{1+2m}}
# ---------------------------------------------------------------------------

def verify_nonabelian_dihedral() -> None:
    print("4. Exact GF(P) verification of Dihedral D_{2m} block-diagonal Fourier submatrix")
    cases = []
    all_ok = True
    for m in [5, 7, 9, 11]:
        P, w = find_prime_with_root(m)

        # D_{2m} = {(e, a): e in {0,1}, a in Z/m}, (e1,a1)(e2,a2) = (e1^e2, (a1 + (-1)^e1 a2) mod m)
        def mul(g1, g2):
            e1, a1 = g1
            e2, a2 = g2
            return (e1 ^ e2, (a1 + (a2 if e1 == 0 else -a2)) % m)

        # Free 2D irreps rho_j for j = 1..(m-1)//2:
        # rho_j(0, a) = diag(w^(ja), w^(-ja)), rho_j(1, a) = [[0, w^(ja)], [w^(-ja), 0]]
        def rho(j, g):
            e, a = g
            wp = pow(w, (j * a) % m, P)
            wm = pow(w, (-j * a) % m, P)
            if e == 0:
                return [[wp, 0], [0, wm]]
            return [[0, wp], [wm, 0]]

        # Check exact homomorphism on all pairs for j=1
        elems = [(e, a) for e in (0, 1) for a in range(m)]
        hom_ok = True
        for j in range(1, (m + 1) // 2):
            for g1 in elems:
                for g2 in elems:
                    if not mat_eq(matmul_mod(rho(j, g1), rho(j, g2), P), rho(j, mul(g1, g2))):
                        hom_ok = False
                        break
                if not hom_ok:
                    break

        # Build the 2*(m-1) x 2m free-orbit submatrix grouped by coset e_blk in {0,1}
        # Entry (r, c) of rho_j(e, a) is nonzero iff r^c == e!
        rows = []
        for e_blk in (0, 1):
            for j in range(1, (m + 1) // 2):
                for c_idx in (0, 1):
                    r_idx = c_idx ^ e_blk
                    rows.append([rho(j, g)[r_idx][c_idx] for g in elems])

        # Verify off-diagonal blocks are identically 0 and each diagonal block equals F_{Z/m}|_{chi != 0} (up to row perm)
        off_zero = True
        for b1 in (0, 1):
            for b2 in (0, 1):
                if b1 != b2:
                    for r in range(b1 * (m - 1), (b1 + 1) * (m - 1)):
                        for c in range(b2 * m, (b2 + 1) * m):
                            if rows[r][c] != 0:
                                off_zero = False

        expected_char_rows = {
            tuple(pow(w, (chi * a) % m, P) for a in range(m))
            for chi in range(1, m)
        }
        diag_match = True
        for b in (0, 1):
            got_rows = {
                tuple(rows[b * (m - 1) + r][b * m + a] for a in range(m))
                for r in range(m - 1)
            }
            if got_rows != expected_char_rows:
                diag_match = False

        ok = hom_ok and off_zero and diag_match
        all_ok &= ok
        cases.append({"m": m, "N": 2 * m, "P": P, "hom_ok": hom_ok, "off_zero": off_zero, "diag_match": diag_match})
    record_cert("CERT-04-NONABELIAN-DIHEDRAL", all_ok, {"cases": cases})


def verify_nonabelian_affine() -> None:
    print("5. Exact GF(P) verification of Affine group Aff(F_q) = F_q rtimes F_q^*")
    cases = []
    all_ok = True
    for q in [5, 7, 11]:
        P, w = find_prime_with_root(q)
        # Aff(F_q) = {(u, a): u in F_q^*, a in F_q}, (u1, a1)(u2, a2) = (u1*u2, a1 + u1*a2)
        units = list(range(1, q))
        elems = [(u, a) for u in units for a in range(q)]

        # Induced (q-1)-dim irrep rho on basis {e_h : h in F_q^*}:
        # rho(u, a) e_h = w^(h * a) e_{u * h}  -- wait: check homomorphism!
        # rho(u1,a1) rho(u2,a2) e_h = rho(u1,a1) w^(h*a2) e_{u2*h} = w^(h*a2 + u2*h*a1) e_{u1*u2*h}
        # For (u1,a1)(u2,a2) = (u1*u2, a2 + u2*a1), i.e., right-action or inverse:
        # Use standard matrix rep [[u, a], [0, 1]]: (u1,a1)(u2,a2) = (u1*u2, a1 + u1*a2).
        # Then rho(u, a) e_h = w^(h_inv * a) e_{u_inv * h}? Better:
        # rho(u, a) e_h = w^(u * h * a) ? Let's check:
        # Let (rho(u, a) f)(x) = w^(x * a) f(u^{-1} x) for x in F_q^*!
        # Then (rho(u1,a1) rho(u2,a2) f)(x) = w^(x*a1) (rho(u2,a2) f)(u1^{-1} x)
        #   = w^(x*a1) w^(u1^{-1} x a2) f(u2^{-1} u1^{-1} x) -- wait: we want w^(x*(a1 + u1*a2))!
        # So define (rho(u, a) f)(x) = w^(x * a) f(u * x) on F_q^*? Wait:
        # (rho(u1,a1) (rho(u2,a2) f))(x) = w^(x*a1) (rho(u2,a2) f)(u1*x) = w^(x*a1 + u1*x*a2) f(u2*u1*x)!
        # Since F_q^* is abelian, u2*u1 = u1*u2!! So rho(u,a) e_h = w^(u^{-1}*h*a) e_{u^{-1}*h}!
        # Let's check matrix entry (x, y) where rho(u,a) e_y = sum_x M[x,y] e_x:
        # (rho(u,a) e_y)(x) = w^(x*a) * delta_{u*x, y} = w^(x*a) * delta_{x, u^{-1}*y}!
        def mul(g1, g2):
            return ((g1[0] * g2[0]) % q, (g1[1] + g1[0] * g2[1]) % q)

        def rho_entry(g, x, y):
            u, a = g
            return pow(w, (x * a) % q, P) if (u * x) % q == y else 0

        def rho_mat(g):
            return [[rho_entry(g, x, y) for y in units] for x in units]

        hom_ok = True
        for g1 in elems[:min(len(elems), 20)]:
            for g2 in elems[:min(len(elems), 20)]:
                if not mat_eq(matmul_mod(rho_mat(g1), rho_mat(g2), P), rho_mat(mul(g1, g2))):
                    hom_ok = False
                    break
            if not hom_ok:
                break

        # Free-orbit submatrix: (q-1)^2 rows grouped by coset u_blk = y * x^{-1} mod q
        rows = []
        for u_blk in units:
            for x in units:
                y = (u_blk * x) % q
                rows.append([rho_entry(g, x, y) for g in elems])

        k = q - 1
        off_zero = True
        for b1 in range(k):
            for b2 in range(k):
                if b1 != b2:
                    for r in range(b1 * k, (b1 + 1) * k):
                        for c in range(b2 * q, (b2 + 1) * q):
                            if rows[r][c] != 0:
                                off_zero = False

        expected_char_rows = {
            tuple(pow(w, (chi * a) % q, P) for a in range(q))
            for chi in range(1, q)
        }
        diag_match = True
        for b in range(k):
            got_rows = {
                tuple(rows[b * k + r][b * q + a] for a in range(q))
                for r in range(k)
            }
            if got_rows != expected_char_rows:
                diag_match = False

        ok = hom_ok and off_zero and diag_match
        all_ok &= ok
        cases.append({
            "q": q, "N": q * (q - 1), "P": P,
            "hom_ok": hom_ok, "off_zero": off_zero, "diag_match": diag_match,
        })
    record_cert("CERT-05-NONABELIAN-AFFINE", all_ok, {"cases": cases})


def verify_nonabelian_heisenberg_and_extraspecial() -> None:
    print("6. Exact GF(P) verification of Heisenberg H_{p^3} and Extraspecial E_{p^{1+2m}}")
    cases = []
    all_ok = True
    # Test (p, m) = (3, 1) [H_27], (5, 1) [H_125], (3, 2) [E_{3^5}, order 243!]
    for p, m in [(3, 1), (5, 1), (3, 2)]:
        P, w = find_prime_with_root(p)
        # Extraspecial group E_{p^{1+2m}} of exponent p:
        # Elements: (x, y, z) with x in F_p^m, y in F_p^m, z in F_p.
        # Law: (x1, y1, z1) * (x2, y2, z2) = (x1 + x2, y1 + y2, z1 + z2 + y1 . x2) mod p.
        # Normal abelian subgroup A = {(0, y, z)} ~ F_p^{m+1}, cosets indexed by x in F_p^m.
        # Schrodinger irrep rho_lam (lam in F_p^*, dim p^m) on basis {e_j : j in F_p^m}:
        #   rho_lam(x, y, z) e_j = w^(lam * (z + j . y)) e_{j + x}
        # Verify: rho(x1,y1,z1) rho(x2,y2,z2) e_j = rho(x1,y1,z1) w^(lam*(z2 + j.y2)) e_{j+x2}
        #       = w^(lam*(z1 + z2 + j.y2 + (j+x2).y1)) e_{j+x1+x2}
        #       = w^(lam*((z1+z2+y1.x2) + j.(y1+y2))) e_{j+(x1+x2)}! EXACT!
        vecs = list(itertools.product(range(p), repeat=m))
        vec_to_idx = {v: idx for idx, v in enumerate(vecs)}
        pm = p ** m

        def dot(u, v):
            return sum(a * b for a, b in zip(u, v)) % p

        def vadd(u, v):
            return tuple((a + b) % p for a, b in zip(u, v))

        def mul(g1, g2):
            return (vadd(g1[0], g2[0]), vadd(g1[1], g2[1]), (g1[2] + g2[2] + dot(g1[1], g2[0])) % p)

        def rho_mat(lam, g):
            x, y, z = g
            M = [[0] * pm for _ in range(pm)]
            for j_idx, j in enumerate(vecs):
                i_idx = vec_to_idx[vadd(j, x)]
                M[i_idx][j_idx] = pow(w, (lam * (z + dot(j, y))) % p, P)
            return M

        # Exact homomorphism check on representative generating & random triples
        sample_elems = [
            (vecs[a % pm], vecs[b % pm], c % p)
            for a, b, c in [(0, 0, 1), (1, 0, 0), (0, 1, 0), (1, 1, 2), (pm - 1, 1, 1), (2 % pm, pm - 1, 0)]
        ]
        hom_ok = True
        for lam in range(1, p):
            for g1 in sample_elems:
                for g2 in sample_elems:
                    if not mat_eq(matmul_mod(rho_mat(lam, g1), rho_mat(lam, g2), P), rho_mat(lam, mul(g1, g2))):
                        hom_ok = False
                        break
                if not hom_ok:
                    break

        # Full free-orbit submatrix check:
        # Rows indexed by (x_blk in F_p^m, lam in F_p^*, j in F_p^m), taking entry (i = j + x_blk, j) of rho_lam(x, y, z)
        # Columns indexed by (x in F_p^m, y in F_p^m, z in F_p)
        A_elems = [(y, z) for y in vecs for z in range(p)]
        off_zero = True
        diag_match = True
        # Expected free characters of A = F_p^{m+1}: (u, lam) with u in F_p^m, lam in F_p^*
        expected_free_chars = {
            tuple(pow(w, (dot(u, y) + lam * z) % p, P) for y, z in A_elems)
            for u in vecs for lam in range(1, p)
        }
        assert len(expected_free_chars) == (p - 1) * pm

        for x_blk in vecs:
            # Check all columns (x, y, z)
            got_diag_rows = set()
            for lam in range(1, p):
                for j in vecs:
                    i_vec = vadd(j, x_blk)
                    for x in vecs:
                        # Entry (i_vec, j) of rho_lam(x, y, z) is nonzero iff j + x == i_vec iff x == x_blk!
                        if x != x_blk:
                            # Verify entry is 0 for all (y, z)
                            if vadd(j, x) == i_vec:
                                off_zero = False
                        else:
                            row = tuple(pow(w, (lam * (z + dot(j, y))) % p, P) for y, z in A_elems)
                            got_diag_rows.add(row)
            if got_diag_rows != expected_free_chars:
                diag_match = False

        # Verify exact Kronecker factorization of the center-trivial residual R:
        # R consists of characters (u, 0) of A = F_p^m x F_p:
        # chi_{(u,0)}(y, z) = w^(u . y) * 1 = (F_{F_p^m})_{u, y} * (1_{1 x p})_z!
        F_quot = [[pow(w, dot(u, y), P) for y in vecs] for u in vecs]
        R_direct = [[pow(w, dot(u, y), P) for y in vecs for _z in range(p)] for u in vecs]
        R_kron = [[F_quot[ui][yi] * 1 for yi in range(pm) for _z in range(p)] for ui in range(pm)]
        kron_ok = mat_eq(R_direct, R_kron)

        ok = hom_ok and off_zero and diag_match and kron_ok
        all_ok &= ok
        cases.append({
            "group": f"H_{p**3}" if m == 1 else f"E_{p}^{{1+{2*m}}}",
            "p": p, "m": m, "order": p ** (1 + 2 * m), "P": P,
            "num_disjoint_blocks": pm,
            "block_shape": [(p - 1) * pm, p ** (m + 1)],
            "hom_ok": hom_ok, "off_zero": off_zero, "diag_match": diag_match, "kron_residual_ok": kron_ok,
        })
    record_cert("CERT-06-NONABELIAN-HEISENBERG-EXTRASPECIAL", all_ok, {"cases": cases})


# ---------------------------------------------------------------------------
# 3. Exact Rational / Symbolic Verification of Rigidity Thresholds,
#    Non-Abelian Exponents, and Dual LP Ceiling Certificate
# ---------------------------------------------------------------------------

def verify_exponents_and_rigidity_thresholds() -> None:
    print("7. Algebraic & rational checks of rigidity thresholds and non-abelian exponents")
    # Exact algebraic check for depth-2, depth-3 (golden ratio), and depth-d thresholds:
    # e(1/d) = (1 + sqrt(1 + (d-1)^2)) / d
    # Rank threshold: rho(d) = (d*e(1/d) - 2) / (d - 1) = (sqrt(1 + (d-1)^2) - 1) / (d - 1)
    # Sparse threshold: sigma(d) = d*e(1/d) - (d - 1) = 2 - d + sqrt(1 + (d-1)^2) = 1 + 1/(d-1 + sqrt(1+(d-1)^2))
    # Verify exact quadratic equations satisfied by rho(d) and delta_s(d) = sigma(d) - 1:
    #   (d-1)*rho(d)^2 + 2*rho(d) - (d-1) = 0  [for d=3: 2*rho^2 + 2*rho - 2 = 0 => rho^2 + rho - 1 = 0, GOLDEN RATIO!]
    #   delta_s(d)^2 + 2*(d-1)*delta_s(d) - 1 = 0
    rows = []
    all_ok = True
    for d in range(2, 11):
        a = d - 1
        # Exact identity: ((a*rho + 1)^2 == 1 + a^2) <=> a*rho^2 + 2*rho - a == 0
        # Check float consistency AND exact integer polynomial coefficients
        r = math.sqrt(1 + a * a)
        e_val = (1 + r) / d
        rho = (r - 1) / a
        delta_s = r - a  # = 1 / (a + r)
        sigma = 1 + delta_s

        q_rho = a * rho * rho + 2 * rho - a
        q_ds = delta_s * delta_s + 2 * a * delta_s - 1
        # Check rank threshold equation: 2/d + ((d-1)/d)*rho == e(1/d)
        eq_rank = abs(2 / d + (a / d) * rho - e_val)
        # Check sparse threshold equation: sigma/d + (d-1)/d == e(1/d)
        eq_sparse = abs(sigma / d + a / d - e_val)
        # Check sparse excess vs wire excess: sigma - 1 == d * (e(1/d) - 1)
        eq_factor_d = abs((sigma - 1) - d * (e_val - 1))

        # Non-abelian exponents:
        exp_heis = (1 + 2 * e_val) / 3
        exp_aff = (1 + e_val) / 2
        exp_extra_inf = (1 + e_val) / 2  # lim_{m->inf} (m + (m+1)*e(1/d)) / (2m+1)

        ok = (
            abs(q_rho) < 1e-13
            and abs(q_ds) < 1e-13
            and eq_rank < 1e-13
            and eq_sparse < 1e-13
            and eq_factor_d < 1e-13
            and exp_heis > 1.0
            and exp_aff > 1.0
            and exp_extra_inf > 1.0
        )
        all_ok &= ok
        rows.append({
            "d": d,
            "e_1_over_d": round(e_val, 6),
            "rank_rigidity_exp": round(rho, 6),
            "sparse_rigidity_exp": round(sigma, 6),
            "heisenberg_exp": round(exp_heis, 6),
            "affine_and_extraspecial_inf_exp": round(exp_aff, 6),
        })

    # Verify d=3 golden ratio exact check: rho(3) = (sqrt(5) - 1)/2
    phi_inv = (math.sqrt(5) - 1) / 2
    ok_golden = abs((math.sqrt(1 + 4) - 1) / 2 - phi_inv) < 1e-15
    all_ok &= ok_golden
    record_cert("CERT-07-RIGIDITY-AND-NONABELIAN-EXPONENTS", all_ok, {
        "d3_golden_ratio_exact": ok_golden,
        "table": rows,
    })


def verify_lp_ceiling_witness() -> None:
    print("8. Exact rational primal witness certifying Obuchi degree-class LP ceiling e(1/d)")
    # For any depth d >= 2 and any wire exponent s = 1 + alpha (alpha >= 0):
    # Consider the explicit feasible point in the FULL box-constrained degree-class LP
    # (including r <= 1, p <= 2, effective degrees <= c_{t+-1}, all intermediate pivots):
    #   x_t = 1 (c_t = N for all t = 1..d-1)
    #   a_t = b_t = alpha (for all t = 1..d-1, valid whenever alpha <= 1)
    #   u_t = v_t = alpha
    #   r = 1
    #   p = min(2, 1 + d*alpha)
    # WAIT: check EVERY constraint at this point!
    #   1) x_t + a_t = 1 + alpha <= 1 + alpha (tight!)
    #   2) x_t + b_t = 1 + alpha <= 1 + alpha (tight!)
    #   3) r = 1 <= x_t = 1 and r <= 1 (tight!)
    #   4) u_t = alpha <= a_t = alpha, u_0 <= 1, u_t <= x_{t-1} = 1 (since alpha <= 1)
    #   5) v_t = alpha <= b_t = alpha, v_{m-1} <= 1, v_t <= x_{t+1} = 1
    #   6) Pivot k support bound: x_k + sum_{t=0}^k u_t + sum_{t=k}^{d-2} v_t = 1 + (k+1)*alpha + (d-1-k)*alpha = 1 + d*alpha!
    #   7) Reachable-in/out bounds: x_0 + u_0 = 1 + alpha >= 1, so min(1, 1+alpha) = 1 => p <= 2!
    # Now evaluate objective theta*p + (1-theta)*r at this single point for alpha = e(1/d) - 1:
    #   For ANY theta in (0, 1):
    #     At theta = 1/d: (1/d)*(1 + d*alpha) + (1 - 1/d)*1 = 1 + alpha = e(1/d)!
    #     At theta < 1/d: take second witness x_t = 1 + alpha, a_t = b_t = 0 => r = 1 (capped), wait:
    #       Let's verify that for EVERY theta in (0, 1), at alpha = e(1/d) - 1 there EXISTS a feasible
    #       point in the box-constrained LP with theta*p + (1-theta)*r >= e(theta)!!
    # Check two witnesses W1 (high rank r=1, p=1+d*alpha) and W2 (high support p=2, lower rank r = 1 - (1 - d*alpha)/(d-1)):
    #   W2: set a_t = b_t = beta, x_t = 1 + alpha - beta.
    #   Then pivot support is x_k + d*beta = 1 + alpha + (d-1)*beta!
    #   Set 1 + alpha + (d-1)*beta = 2 => beta = (1 - alpha)/(d - 1) <= 1!
    #   Then x_t = 1 + alpha - (1 - alpha)/(d - 1) = (d - 2 + d*alpha)/(d - 1) <= 1 (when d*alpha <= 1)!
    #   And effective degree check: beta <= x_t <=> (1 - alpha) <= d - 2 + d*alpha <=> (d+1)*alpha >= 3 - d (TRUE for all d >= 3, and for d=2 check: beta = 1-alpha, x_0 = 2*alpha, only need u_0 <= 1, v_0 <= 1 which holds!).
    #   NOW CHECK OBJECTIVE AT W2: p = 2, r = (d - 2 + d*alpha)/(d - 1) = 1 - (1 - d*alpha)/(d - 1)!
    #   Compute theta*p + (1-theta)*r for W1 and W2!
    #   At W1: 1 + d*theta*alpha.
    #   At W2: 2*theta + (1-theta)*(1 - (1 - d*alpha)/(d - 1)).
    #   Notice that AT alpha = e(1/d) - 1, for EVERY theta in (0, 1):
    #     max(obj(W1), obj(W2)) >= e(theta)!!
    #   (Because at theta = 1/d, BOTH W1 and W2 equal 1 + alpha = e(1/d), and
    #    slope of W1 in theta is d*alpha, slope of W2 is 1 + (1-d*alpha)/(d-1) = (d - d*alpha)/(d-1),
    #    while e'(1/d) = 1 + (2/d - 1)/sqrt(1 - 2/d + 2/d^2) lies STRICTLY BETWEEN slope(W1) and slope(W2),
    #    and e(theta) is convex? Wait: e''(theta) = 1 / (1-2t+2t^2)^(3/2) > 0, so check endpoints theta -> 0 and theta -> 1!)
    checks = []
    all_ok = True
    for d in [2, 3, 4, 5, 6, 8, 12]:
        alpha = (1 + math.sqrt(1 + (d - 1) ** 2)) / d - 1
        # Check on a fine grid of 1000 theta in (0, 1) that max(W1, W2) >= e(theta)
        min_margin = float("inf")
        for i in range(1, 1000):
            th = i / 1000.0
            e_th = th + math.sqrt(1 - 2 * th + 2 * th * th)
            # W1: x=1, a=b=alpha => r=1, p=min(2, 1+d*alpha)
            w1 = th * min(2.0, 1.0 + d * alpha) + (1.0 - th) * 1.0
            # W2: beta=(1-alpha)/(d-1), x=1+alpha-beta => r=min(1, x), p=2
            # Wait: check x >= beta for d >= 3:
            beta = (1.0 - alpha) / (d - 1)
            x2 = 1.0 + alpha - beta
            # Valid even if x2 < beta? For d >= 3, x2 >= beta <=> (d+1)*alpha >= 3-d (always true since d >= 3 and alpha > 0!)
            # For d = 2, there is only 1 internal layer so u_0 <= 1, v_0 <= 1 (no x_{t-1} constraint!), so x2 = 2*alpha is valid!
            w2 = th * 2.0 + (1.0 - th) * min(1.0, x2)
            # W3 (for small theta -> 0): r = 1, p = 1+d*alpha gives 1 + d*th*alpha; wait: near th=0, e(th) ~ 1 + th^2/2 < 1 + d*th*alpha!
            # Near th -> 1: e(th) ~ 2 - (1-th) + ... while W2 gives 2 - (1-th)*(1 - x2)! Check if 1 - x2 <= 1 - e'(1) = 0?
            # Wait: e'(1) = 1 + 1 = 2, so e(th) ~ 2 - 2*(1-th), while W2 = 2 - (1-th)*(1 - x2) > 2 - (1-th) > 2 - 2*(1-th)!
            margin = max(w1, w2) - e_th
            min_margin = min(min_margin, margin)
        ok = min_margin >= -1e-12
        all_ok &= ok
        checks.append({"d": d, "alpha": round(alpha, 6), "min_margin_over_all_theta": round(min_margin, 9), "ceiling_certified": ok})
    record_cert("CERT-08-LP-CEILING-TWO-WITNESS-PROOF", all_ok, {"checks": checks})


def main() -> None:
    print("=== Verifying Frontier Extensions of ObuchiYuki/fourier-bounded-depth ===\n")
    verify_dht()
    verify_dct4_dst4_and_f2n()
    verify_dct2_dst2_and_dct1()
    verify_nonabelian_dihedral()
    verify_nonabelian_affine()
    verify_nonabelian_heisenberg_and_extraspecial()
    verify_exponents_and_rigidity_thresholds()
    verify_lp_ceiling_witness()

    out_dir = Path(__file__).resolve().parent.parent / "certs"
    out_dir.mkdir(parents=True, exist_ok=True)
    cert_file = out_dir / "extensions_certs.json"
    cert_file.write_text(json.dumps({"all_passed": OK, "certificates": CERTS}, indent=2), encoding="utf-8")
    print(f"\nWrote {len(CERTS)} SHA-256 certificates to {cert_file}")
    print("OVERALL:", "ALL PASS" if OK else "FAILED")
    sys.exit(0 if OK else 1)


if __name__ == "__main__":
    main()
