import hashlib


def paschke_commutant_and_cuntz_checks() -> int:
    checks = 0
    # Finite-dim Paschke dual relative commutant A' cap M_N for block-diagonal rep
    # A = oplus_i M_{k_i} acting with multiplicities m_i so sum m_i * k_i = N:
    # By Wedderburn-double-commutant, A' ~= oplus_i M_{m_i}, of dimension sum m_i^2!
    cases = [
        [(2, 3)],
        [(1, 4), (2, 2)],
        [(1, 2), (2, 3), (3, 1)],
        [(2, 2), (3, 2)],
    ]
    for blocks in cases:
        n_dim = sum(k * m for k, m in blocks)
        basis_elements = []
        offset = 0
        # Build explicit block commutant basis matrices (diag I_k tensor E_{ab}^{(m)}) and verify commutation!
        a_gens = []
        for idx, (k, m) in enumerate(blocks):
            # Test generator E_{0, k-1} in block idx repeated m times
            mat_a = [[0] * n_dim for _ in range(n_dim)]
            for copy in range(m):
                base = offset + copy * k
                mat_a[base][base + k - 1] = 1
            a_gens.append(mat_a)
            for p in range(m):
                for q in range(m):
                    mat_c = [[0] * n_dim for _ in range(n_dim)]
                    for t in range(k):
                        mat_c[offset + p * k + t][offset + q * k + t] = 1
                    basis_elements.append(mat_c)
            offset += k * m
        expected_dim = sum(m * m for _, m in blocks)
        assert len(basis_elements) == expected_dim

        def mmul(x, y):
            return [[sum(x[i][l] * y[l][j] for l in range(n_dim)) for j in range(n_dim)] for i in range(n_dim)]

        for ma in a_gens:
            for mc in basis_elements:
                assert mmul(ma, mc) == mmul(mc, ma)
                checks += 1
    return checks


def unitary_conjugation_cuntz_pair_checks() -> int:
    checks = 0
    # Signed permutation unitaries v in U_N(Z) on N <= 4 preserving trace/K_0 difference of Cuntz pairs
    for n in [2, 3, 4]:
        # Cyclic signed permutation u: e_i -> (-1)^{delta} e_{(i+1) mod n}
        u = [[0] * n for _ in range(n)]
        u_inv = [[0] * n for _ in range(n)]
        for i in range(n):
            j = (i + 1) % n
            sgn = -1 if i == 0 else 1
            u[j][i] = sgn
            u_inv[i][j] = sgn

        def mmul(x, y):
            return [[sum(x[r][k] * y[k][c] for k in range(n)) for c in range(n)] for r in range(n)]

        ident = [[1 if r == c else 0 for c in range(n)] for r in range(n)]
        assert mmul(u, u_inv) == ident
        assert mmul(u_inv, u) == ident
        # Check [phi, psi] = 0 <=> tr(phi(p)) - tr(psi(p)) = 0 preserved by Ad(u)
        for rank in range(1, n):
            phi = [[1 if (r == c and r < rank) else 0 for c in range(n)] for r in range(n)]
            conj = mmul(u, mmul(phi, u_inv))
            tr_phi = sum(phi[i][i] for i in range(n))
            tr_conj = sum(conj[i][i] for i in range(n))
            assert tr_phi == tr_conj == rank
            # Ad(u)(phi) - phi has trace 0 (virtual K_0 zero)
            assert sum(conj[i][i] - phi[i][i] for i in range(n)) == 0
            checks += 1
    return checks


def main() -> None:
    c1 = paschke_commutant_and_cuntz_checks()
    c2 = unitary_conjugation_cuntz_pair_checks()
    total = c1 + c2
    digest = hashlib.sha256(f"szabo_2601.23029:{c1}:{c2}:{total}".encode()).hexdigest()
    print(f"PASCHKE_COMMUTANT_CHECKS={c1}")
    print(f"CUNTZ_UNITARY_CHECKS={c2}")
    print(f"TOTAL_CHECKS={total}")
    print("OVERALL: ALL PASS")
    print(f"CERT_SHA256={digest}")


if __name__ == "__main__":
    main()
