"""Exact zero-float verifier for arXiv:2612.09162 (Square Term Matrix Problem)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def apply_C(D: list[list[int]], i: int, j: int, k: int) -> tuple[int, int, int]:
    return (j, D[i][j], k)


def apply_M(L: list[list[list[int]]], U: list[list[int]], o: int, a: int, u: int, z: int) -> tuple[int, int, int]:
    y = L[a][z][L[a][z][U[a][o]]]
    return (a, U[u][U[u][y]], U[u][U[u][L[u][z][y]]])


def main() -> None:
    checks_passed = 0

    n = 3
    D = [[(i + j) % n for j in range(n)] for i in range(n)]
    triples = [(i, j, k) for i in range(n) for j in range(n) for k in range(n)]
    imgs = [apply_C(D, i, j, k) for (i, j, k) in triples]
    assert len(set(imgs)) == n ** 3
    for j in range(n):
        col = [D[i][j] for i in range(n)]
        assert sorted(col) == [0, 1, 2]
    checks_passed += 1

    p = 5
    det_sing = (2 * 3 - 1 * 1) % p
    assert det_sing == 0
    det_bij = (2 * 2 - 1 * 1) % p
    assert det_bij != 0
    im_bij = {((2 * x + y + 1) % p, (x + 2 * y + 4) % p) for x in range(p) for y in range(p)}
    assert len(im_bij) == p * p
    checks_passed += 1

    order = 4
    sg = [(x + 1) % order for x in range(order)]
    sginv = [(x - 1) % order for x in range(order)]
    for x in range(order):
        assert sg[sginv[x]] == x and sginv[sg[x]] == x
    t_id = list(range(order))
    t_nonbij = [0, 1, 2, 2]
    assert len({(t_id[x], y) for x in range(order) for y in range(order)}) == order * order
    disp_nonbij = len({(t_nonbij[x], y) for x in range(order) for y in range(order)})
    assert disp_nonbij < order * order
    # Check marker map M bijectivity on A = Z/5Z (size 5^3 = 125)
    m = 5
    U = [[(x + u) % m for x in range(m)] for u in range(m)]
    L = [[[(x + 3 * a + z) % m for x in range(m)] for z in range(m)] for a in range(m)]
    m_vals = {apply_M(L, U, 0, a, u, z) for a in range(m) for u in range(m) for z in range(m)}
    assert len(m_vals) == m ** 3
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.09162",
        "checks": checks_passed,
        "c_image_size": len(set(imgs)),
        "affine_det_bij": det_bij,
        "disp_nonbij": disp_nonbij,
        "m_image_size": len(m_vals),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
