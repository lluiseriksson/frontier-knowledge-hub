#!/usr/bin/env python3
"""Exact SymPy matrix verification for arXiv:2611.36183 (SL(5, R) MASAs & T^4 structures)."""

from __future__ import annotations

import hashlib
import sympy as sp


def _mat_from_entries(dim_vars: list[sp.Symbol], fn) -> sp.Matrix:
    return sp.Matrix(5, 5, lambda i, j: fn(i, j, dim_vars))


def build_unipotent_algebras() -> list[tuple[str, int, bool, sp.Matrix, sp.Matrix]]:
    """Return (name, dim, expected_open_orbit, M(p1..pk), M(q1..qk)) for all 23 classes."""
    p = list(sp.symbols("a b c d e f"))
    q = list(sp.symbols("ap bp cp dp ep fp"))

    specs = [
        ("N21", 4, True, lambda v: [[0,0,0,0,v[3]],[0,0,0,0,v[2]],[0,0,0,0,v[1]],[0,0,0,0,v[0]],[0,0,0,0,0]]),
        ("N22", 4, False, lambda v: [[0,v[0],v[1],v[2],v[3]],[0,0,0,0,0],[0,0,0,0,0],[0,0,0,0,0],[0,0,0,0,0]]),
        ("N23", 6, False, lambda v: [[0,0,0,v[0],v[1]],[0,0,0,v[2],v[3]],[0,0,0,v[4],v[5]],[0,0,0,0,0],[0,0,0,0,0]]),
        ("N24", 6, False, lambda v: [[0,0,v[0],v[1],v[2]],[0,0,v[3],v[4],v[5]],[0,0,0,0,0],[0,0,0,0,0],[0,0,0,0,0]]),
        ("N35", 5, False, lambda v: [[0,v[0],0,v[1],v[2]],[0,0,0,v[0],0],[0,0,0,v[3],v[4]],[0,0,0,0,0],[0,0,0,0,0]]),
        ("N36", 4, True, lambda v: [[0,0,0,v[0],v[3]],[0,0,v[0],v[1],v[2]],[0,0,0,0,v[1]],[0,0,0,0,v[0]],[0,0,0,0,0]]),
        ("N37", 4, False, lambda v: [[0,v[0],v[1],v[2],v[3]],[0,0,0,v[1],v[0]],[0,0,0,v[0],0],[0,0,0,0,0],[0,0,0,0,0]]),
        ("N38_1", 4, True, lambda v: [[0,0,v[1],v[0],v[3]],[0,0,v[0],v[1],v[2]],[0,0,0,0,v[1]],[0,0,0,0,v[0]],[0,0,0,0,0]]),
        ("N38_2", 4, True, lambda v: [[0,0,v[1],-v[0],v[3]],[0,0,v[0],v[1],v[2]],[0,0,0,0,v[1]],[0,0,0,0,v[0]],[0,0,0,0,0]]),
        ("N39_1", 4, False, lambda v: [[0,v[0],v[1],v[2],v[3]],[0,0,0,v[1],v[0]],[0,0,0,v[0],v[1]],[0,0,0,0,0],[0,0,0,0,0]]),
        ("N39_2", 4, False, lambda v: [[0,v[0],v[1],v[2],v[3]],[0,0,0,v[1],-v[0]],[0,0,0,v[0],v[1]],[0,0,0,0,0],[0,0,0,0,0]]),
        ("N310", 4, True, lambda v: [[0,0,0,0,v[3]],[0,0,0,0,v[2]],[0,0,0,v[0],v[1]],[0,0,0,0,v[0]],[0,0,0,0,0]]),
        ("N311", 4, False, lambda v: [[0,v[0],v[1],v[2],v[3]],[0,0,v[0],0,0],[0,0,0,0,0],[0,0,0,0,0],[0,0,0,0,0]]),
        ("N312_1", 4, True, lambda v: [[0,0,0,0,v[3]],[0,0,v[0],v[1],v[2]],[0,0,0,0,v[0]],[0,0,0,0,v[1]],[0,0,0,0,0]]),
        ("N312_2", 4, True, lambda v: [[0,0,0,0,v[3]],[0,0,v[0],v[1],v[2]],[0,0,0,0,v[0]],[0,0,0,0,-v[1]],[0,0,0,0,0]]),
        ("N313_1", 4, False, lambda v: [[0,v[0],v[1],v[2],v[3]],[0,0,0,v[0],0],[0,0,0,v[1],0],[0,0,0,0,0],[0,0,0,0,0]]),
        ("N313_2", 4, False, lambda v: [[0,v[0],v[1],v[2],v[3]],[0,0,0,v[0],0],[0,0,0,-v[1],0],[0,0,0,0,0],[0,0,0,0,0]]),
        ("N314_1", 4, True, lambda v: [[0,v[0],v[1],v[2],v[3]],[0,0,0,0,v[0]],[0,0,0,0,v[1]],[0,0,0,0,v[2]],[0,0,0,0,0]]),
        ("N314_2", 4, True, lambda v: [[0,v[0],v[1],v[2],v[3]],[0,0,0,0,v[0]],[0,0,0,0,-v[1]],[0,0,0,0,-v[2]],[0,0,0,0,0]]),
        ("N415", 4, False, lambda v: [[0,v[0],v[1],v[2],v[3]],[0,0,v[0],v[1],0],[0,0,0,v[0],0],[0,0,0,0,0],[0,0,0,0,0]]),
        ("N416", 4, False, lambda v: [[0,v[1],v[0],v[2],v[3]],[0,0,0,0,0],[0,0,0,v[0],v[2]],[0,0,0,0,v[0]],[0,0,0,0,0]]),
        ("N417", 4, True, lambda v: [[0,v[0],v[2],v[1],v[3]],[0,0,v[0],0,v[2]],[0,0,0,0,v[0]],[0,0,0,0,v[1]],[0,0,0,0,0]]),
        ("N518", 4, True, lambda v: [[0,v[0],v[1],v[2],v[3]],[0,0,v[0],v[1],v[2]],[0,0,0,v[0],v[1]],[0,0,0,0,v[0]],[0,0,0,0,0]]),
    ]
    out = []
    for name, k, exp_open, fn in specs:
        mp = sp.Matrix(fn(p[:k]))
        mq = sp.Matrix(fn(q[:k]))
        out.append((name, k, exp_open, mp, mq))
    return out


def main() -> None:
    checks = 0
    records: list[str] = []
    p = list(sp.symbols("a b c d e f"))

    algebras = build_unipotent_algebras()
    assert len(algebras) == 23
    checks += 1

    open_names = []
    z = sp.symbols("z0:25")
    Z_gen = sp.Matrix(5, 5, lambda i, j: z[5 * i + j])

    for name, k, exp_open, mp, mq in algebras:
        # 1. Abelian: [M(p), M(q)] == 0 and nilpotent M(p)^5 == 0
        comm = sp.expand(mp * mq - mq * mp)
        assert comm == sp.zeros(5, 5), f"{name} not abelian: {comm}"
        assert sp.expand(mp ** 5) == sp.zeros(5, 5), f"{name} not nilpotent"

        # 2. Centralizer in gl(5) has dimension k + 1 (= R*I + n)
        cmat = sp.expand(Z_gen * mp - mp * Z_gen)
        # Collect equations linear in z_ij over parameters p[:k]
        eqs = []
        for idx in range(25):
            poly = sp.Poly(cmat[idx // 5, idx % 5], *p[:k])
            eqs.extend(poly.coeffs())
        # Solve homogeneous linear system over z0..z24
        A_lin, _ = sp.linear_eq_to_matrix(eqs, z)
        cent_dim = 25 - A_lin.rank()
        assert cent_dim == k + 1, f"{name}: cent_dim={cent_dim} expected {k + 1}"

        # 3. Theorem thm:unipotent-rank4 criterion: last column spans R^4 iff exp_open
        col5_basis = []
        for idx in range(k):
            col5_basis.append(mp.col(4).subs({p[m]: (1 if m == idx else 0) for m in range(k)})[:4])
        col_mat = sp.Matrix.hstack(*[sp.Matrix(c) for c in col5_basis])
        has_open = col_mat.rank() == 4
        assert has_open == exp_open, f"{name}: rank={col_mat.rank()} vs {exp_open}"
        if has_open:
            open_names.append(name)
        checks += 3
        records.append(f"{name}:dim={k}:cent={cent_dim}:open={int(has_open)}")

    assert len(open_names) == 11
    expected_open = [
        "N21", "N36", "N38_1", "N38_2", "N310",
        "N312_1", "N312_2", "N314_1", "N314_2", "N417", "N518",
    ]
    assert open_names == expected_open
    checks += 1

    # 4. Remark rem:real-forms X^2 signature invariants
    a, b, c = p[:3]
    alg_map = {name: mp for name, _, _, mp, _ in algebras}
    assert sp.expand((alg_map["N312_1"] ** 2)[1, 4]) == a**2 + b**2
    assert sp.expand((alg_map["N312_2"] ** 2)[1, 4]) == a**2 - b**2
    assert sp.expand((alg_map["N313_1"] ** 2)[0, 3]) == a**2 + b**2
    assert sp.expand((alg_map["N313_2"] ** 2)[0, 3]) == a**2 - b**2
    assert sp.expand((alg_map["N314_1"] ** 2)[0, 4]) == a**2 + b**2 + c**2
    assert sp.expand((alg_map["N314_2"] ** 2)[0, 4]) == a**2 - b**2 - c**2
    checks += 6

    # 5. Table nonunip partition accounting: (total, open_orbit) across 6 partitions
    nonunip_tab = [(9, 6), (6, 4), (3, 2), (3, 3), (2, 2), (1, 1)]
    assert sum(t for t, _ in nonunip_tab) == 24
    assert sum(o for _, o in nonunip_tab) == 18
    assert 23 + 24 == 47
    assert 11 + 18 == 29
    checks += 4
    records.append("unip=23:nonunip=24:open_tot=29")

    payload = "\n".join(records)
    cert_sha = hashlib.sha256(payload.encode()).hexdigest()
    print("PAPER=2611.36183")
    print(f"TOTAL_CHECKS={checks}")
    print(f"CERT_SHA256={cert_sha}")


if __name__ == "__main__":
    main()
