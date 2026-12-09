"""Exact pure-stdlib zero-float verifier for arXiv:2612.10138 (PSL(2,q) Orbit Digraphs)."""
import hashlib
import json


def mat_mul(a: list[list[int]], b: list[list[int]], p: int) -> list[list[int]]:
    return [
        [(a[0][0] * b[0][0] + a[0][1] * b[1][0]) % p, (a[0][0] * b[0][1] + a[0][1] * b[1][1]) % p],
        [(a[1][0] * b[0][0] + a[1][1] * b[1][0]) % p, (a[1][0] * b[0][1] + a[1][1] * b[1][1]) % p],
    ]


def mat_inv(a: list[list[int]], p: int) -> list[list[int]]:
    # In SL(2, p), det = 1, inverse of [[a,b],[c,d]] is [[d,-b],[-c,a]] mod p
    det = (a[0][0] * a[1][1] - a[0][1] * a[1][0]) % p
    assert det == 1
    return [[a[1][1] % p, (-a[0][1]) % p], [(-a[1][0]) % p, a[0][0] % p]]


def psi_step(g: tuple[tuple[int, ...], ...], h: tuple[tuple[int, ...], ...], p: int):
    gm = [[g[0][0], g[0][1]], [g[1][0], g[1][1]]]
    hm = [[h[0][0], h[0][1]], [h[1][0], h[1][1]]]
    gi = mat_inv(gm, p)
    g1 = mat_mul(gi, hm, p)
    return (tuple(map(tuple, g1)), tuple(map(tuple, gi)))


def verify_psl2_orbit_digraph(p: int) -> dict:
    """Verify |O_q| = (p^2 - 1)/2, unipotent conjugates, and psi^3 = id action."""
    assert p >= 3 and p % 2 == 1
    h_unip = [[1, 1], [0, 1]]
    conj_set: set[tuple[tuple[int, int], tuple[int, int]]] = set()
    # Enumerate SL(2, p)
    sl2 = []
    for a in range(p):
        for b in range(p):
            for c in range(p):
                for d in range(p):
                    if (a * d - b * c) % p == 1:
                        sl2.append([[a, b], [c, d]])
    for x in sl2:
        xi = mat_inv(x, p)
        cmat = mat_mul(mat_mul(x, h_unip, p), xi, p)
        conj_set.add(((cmat[0][0], cmat[0][1]), (cmat[1][0], cmat[1][1])))

    # Projective order in PSL(2,p): note -h != h mod p so orbit in PSL has size (p^2-1)/2 or (p^2-1)
    # Wait: unipotent matrix h and -h are distinct in SL(2,p), while in PSL(2,p) they identify with {+x, -x};
    # in SL(2,p), C_SL(<h>) has size 2p (pm upper-unitriangular), |SL(2,p)| = p(p^2-1), so |O_q| = (p^2-1)/2!
    assert len(sl2) == p * (p * p - 1)
    assert len(conj_set) == (p * p - 1) // 2

    # Check psi^3 = id on (g, h) pair and psi^{-1} gamma_x psi = gamma_x
    g_el = [[1, 1], [0, 1]]
    h_el = [[1, 0], [1, 1]]
    x_el = [[2 % p, 1], [1, 1]]
    if (x_el[0][0] * x_el[1][1] - x_el[0][1] * x_el[1][0]) % p != 1:
        x_el = [[1, 2 % p], [0, 1]]
    xi_el = mat_inv(x_el, p)

    # Start (g, h)
    t = (tuple(map(tuple, g_el)), tuple(map(tuple, h_el)))
    p1 = psi_step(t[0], t[1], p)
    p2 = psi_step(p1[0], p1[1], p)
    p3 = psi_step(p2[0], p2[1], p)
    assert p3 == t

    # Check outer automorphism identity: psi^{-1} gamma_x psi(g, h) = (x g x^{-1}, x h x^{-1})
    xgxi = mat_mul(mat_mul(x_el, g_el, p), xi_el, p)
    xhxi = mat_mul(mat_mul(x_el, h_el, p), xi_el, p)
    g1_inv = psi_step(p2[0], p2[1], p)  # psi^{-1} = psi^2; here apply psi^2 to (x*p1[0]*x^-1, x*p1[1]*x^-1)
    gp = mat_mul(mat_mul(x_el, [[p1[0][0][0], p1[0][0][1]], [p1[0][1][0], p1[0][1][1]]], p), xi_el, p)
    hp = mat_mul(mat_mul(x_el, [[p1[1][0][0], p1[1][0][1]], [p1[1][1][0], p1[1][1][1]]], p), xi_el, p)
    res1 = psi_step(tuple(map(tuple, gp)), tuple(map(tuple, hp)), p)
    res2 = psi_step(res1[0], res1[1], p)
    assert res2 == (tuple(map(tuple, xgxi)), tuple(map(tuple, xhxi)))

    return {"p": p, "sl2_order": len(sl2), "orbit_size": len(conj_set), "psi_order_3": True}


def main() -> None:
    r1 = verify_psl2_orbit_digraph(3)
    r2 = verify_psl2_orbit_digraph(5)
    r3 = verify_psl2_orbit_digraph(7)
    assert r1["orbit_size"] == 4 and r2["orbit_size"] == 12 and r3["orbit_size"] == 24

    payload = json.dumps({"paper": "2612.10138", "r1": r1, "r2": r2, "r3": r3}, sort_keys=True)
    cert_sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
