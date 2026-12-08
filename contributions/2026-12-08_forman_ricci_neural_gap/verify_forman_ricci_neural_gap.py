"""Exact zero-float verifier for arXiv:2612.11657 (Forman-Ricci Neural Gap Rule)."""

from fractions import Fraction
import hashlib
import json


def verify_graph_ricci(n_verts: int, edges: list[tuple[int, int]]) -> tuple[int, int]:
    deg = [0] * n_verts
    for u, v in edges:
        assert u != v
        deg[u] += 1
        deg[v] += 1
    assert sum(deg) == 2 * len(edges)
    ric_sum = sum(4 - deg[u] - deg[v] for u, v in edges)
    expected = 4 * len(edges) - sum(d * d for d in deg)
    assert ric_sum == expected
    # Cauchy-Schwarz bound: n * Ric(G) <= 4*m*n - 4*m^2
    m = len(edges)
    assert n_verts * ric_sum <= 4 * m * n_verts - 4 * m * m
    return ric_sum, sum(d * d for d in deg)


def main() -> int:
    checks = 0
    transcript: list[str] = []

    # 1. Families: Cycles C_5, Complete K_4, Bipartite K_{2,3}, Star S_4, Path P_4
    c5 = [(i, (i + 1) % 5) for i in range(5)]
    ric_c5, _ = verify_graph_ricci(5, c5)
    assert ric_c5 == 0  # Every 2-regular graph has zero Forman curvature!

    k4 = [(i, j) for i in range(4) for j in range(i + 1, 4)]
    ric_k4, _ = verify_graph_ricci(4, k4)
    assert ric_k4 == 4 * 6 - 4 * 9 == -12

    k23 = [(i, 2 + j) for i in range(2) for j in range(3)]
    ric_k23, _ = verify_graph_ricci(5, k23)
    assert ric_k23 == 4 * 6 - (2 * 9 + 3 * 4) == -6

    s4 = [(0, i) for i in range(1, 5)]
    ric_s4, _ = verify_graph_ricci(5, s4)
    assert ric_s4 == 4 * 4 - (16 + 4) == -4

    p4 = [(0, 1), (1, 2), (2, 3)]
    ric_p4, _ = verify_graph_ricci(4, p4)
    assert ric_p4 == 4 * 3 - (1 + 4 + 4 + 1) == 2
    checks += 5
    transcript.append("forman_ricci_handshaking_cs:ok")

    # 2. Discrete Ricci-flow edge update g_next = g_curr - alpha * R_G(u,v)
    alpha = Fraction(1, 10)
    g0 = Fraction(1)
    for du, dv in ((2, 2), (3, 4), (1, 2)):
        r_uv = 4 - du - dv
        g1 = g0 - alpha * r_uv
        if r_uv < 0:
            assert g1 > g0
        elif r_uv == 0:
            assert g1 == g0
        else:
            assert g1 < g0
        checks += 1
    transcript.append("ricci_flow_stretch_invariant:ok")

    payload = json.dumps({"checks": checks, "transcript": transcript}, sort_keys=True)
    cert_sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
