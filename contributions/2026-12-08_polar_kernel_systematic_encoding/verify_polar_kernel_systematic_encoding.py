"""Exact modular/integer verifier for arXiv:2612.11412 (Systematic Polar & Mod-r Coding)."""
from __future__ import annotations

import hashlib


def kron_pow_f(n: int) -> list[list[int]]:
    """Exact Kronecker power F^{otimes n} over Z where F = [[1, 0], [1, 1]]."""
    mat = [[1]]
    f = [[1, 0], [1, 1]]
    for _ in range(n):
        nxt = []
        for row_f in f:
            for row_m in mat:
                combined = []
                for entry_f in row_f:
                    combined.extend(entry_f * entry_m for entry_m in row_m)
                nxt.append(combined)
        mat = nxt
    return mat


def mat_mul_mod(a: list[list[int]], b: list[list[int]], mod: int) -> list[list[int]]:
    n = len(a)
    return [[sum(a[i][k] * b[k][j] for k in range(n)) % mod for j in range(n)] for i in range(n)]


def vec_mat_mod(u: list[int], g: list[list[int]], mod: int) -> list[int]:
    n = len(u)
    return [sum(u[i] * g[i][j] for i in range(n)) % mod for j in range(n)]


def main() -> None:
    checks = 0
    transcript: list[str] = []

    # 1. Exact Arikan F^{otimes n} involutiveness G_N^2 = I_N (mod 2) and period r (mod r)
    for n in (1, 2, 3, 4):
        cap_n = 1 << n
        g = kron_pow_f(n)
        assert len(g) == cap_n
        eye_n = [[1 if i == j else 0 for j in range(cap_n)] for i in range(cap_n)]
        # Over F_2: G_N^2 == I_N
        assert mat_mul_mod(g, g, 2) == eye_n
        # Diagonal entries are all 1, strictly upper triangle is all 0 -> det(G_N) = 1 over Z!
        assert all(g[i][i] == 1 for i in range(cap_n))
        assert all(g[i][j] == 0 for i in range(cap_n) for j in range(i + 1, cap_n))
        checks += 3
        transcript.append(f"kron_N{cap_n}:inv_mod2_det1")

    # 2. Systematic encoding & exact decoding for F_2 on N=8 (n=3) with |I| + |F| = N
    g8 = kron_pow_f(3)
    # Information set I = {3, 5, 6, 7} (largest Hamming weights), frozen F = {0, 1, 2, 4}
    info_idx = [3, 5, 6, 7]
    froz_idx = [0, 1, 2, 4]
    assert len(info_idx) + len(froz_idx) == 8
    assert set(info_idx) | set(froz_idx) == set(range(8))
    # Systematic encoding property: choosing u_F = 0, G_II is lower-triangular all-1 diag -> invertible mod 2!
    # Solve x_I = u_I * G_II (mod 2) so u_I = x_I * G_II (since G_II^2 == I_4 mod 2 as well!)
    g_ii = [[g8[i][j] for j in info_idx] for i in info_idx]
    assert mat_mul_mod(g_ii, g_ii, 2) == [[1 if i == j else 0 for j in range(4)] for i in range(4)]
    for x_info in ([1, 0, 1, 1], [0, 1, 1, 0], [1, 1, 1, 1]):
        u_info = vec_mat_mod(x_info, g_ii, 2)
        u_full = [0] * 8
        for idx_pos, pos in enumerate(info_idx):
            u_full[pos] = u_info[idx_pos]
        x_code = vec_mat_mod(u_full, g8, 2)
        # Check systematic match on information positions!
        assert [x_code[pos] for pos in info_idx] == x_info
        # Check decoding back via involution u_rec = x_code * G_N (mod 2)
        u_rec = vec_mat_mod(x_code, g8, 2)
        assert u_rec == u_full
        checks += 3
    transcript.append("sys_N8_ok")

    # 3. Mod-r Bombe channel polarization: over Z/rZ, F^r == I_2 (mod r) for prime r and generally ([[1,0],[r,1]] == I_2 mod r)!
    for r in (2, 3, 5, 7):
        g4 = kron_pow_f(2)
        # F^r = [[1, 0], [r, 1]] == I_2 (mod r), hence G_N^r == I_N (mod r) over Z/rZ!
        cur = g4
        for _ in range(r - 1):
            cur = mat_mul_mod(cur, g4, r)
        assert cur == [[1 if i == j else 0 for j in range(4)] for i in range(4)]
        checks += 1
        transcript.append(f"mod_r{r}:order_divides_{r}")

    cert_sha256 = hashlib.sha256("|".join(transcript).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
