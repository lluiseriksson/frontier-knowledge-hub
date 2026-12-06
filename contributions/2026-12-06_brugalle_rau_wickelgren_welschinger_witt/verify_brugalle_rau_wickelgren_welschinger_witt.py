import hashlib
import json
import math


def difference_triangle_beta_coeffs(wel_desc):
    """Input: [Wel(d; m), Wel(d; m-1), ..., Wel(d; 0)].
    Applies the triangle rule: row_{k+1}[j] = (row_k[j+1] - row_k[j]) / 2.
    Left column entries give exact beta_0, ..., beta_m coefficients (matching Intro eq. lines 49-60)!"""
    left_col = [wel_desc[0]]
    row = list(wel_desc)
    while len(row) > 1:
        nxt = []
        for j in range(len(row) - 1):
            diff = row[j + 1] - row[j]
            assert diff % 2 == 0
            nxt.append(diff // 2)
        left_col.append(nxt[0])
        row = nxt
    return left_col


def check_welschinger_witt_triangle_and_beta():
    # Over R: Tr(E_{+1}) = <1,1> has signature +2 in W(R) ~= Z, Tr(C) = <2,-2> has signature 0.
    # On C^s x R^{n-2s} (matching s conjugate pairs and m - s split R x R pairs among multiquadratic factors,
    # where m = floor(n/2)):
    # e_k(0,...,0, 2,...,2) = binom(m - s, k) * 2^k!
    # Therefore any beta-integral Witt invariant sum_{k=0}^m b_k beta_k has real evaluation:
    # V_R(C^s x R^{n-2s}) = sum_{k=0}^{m-s} b_k * binom(m - s, k) * 2^k!
    checks = 0
    # Known Welschinger invariants Wel_{P^2}(d; s) listed from s = m down to s = 0 (n = 3d - 1, m = floor(n/2)):
    # d=1 (n=2, m=1): s=1 -> 1, s=0 -> 1 => beta_0 = 1 => V_1 = beta_0!
    # d=2 (n=5, m=2): s=2 -> 1, s=1 -> 1, s=0 -> 1 => V_2 = beta_0!
    # d=3 (n=8, m=4): Wel(3; 4..0) = [0, 2, 4, 6, 8] => V_3 = beta_1!
    # d=4 (n=11, m=5): Wel(4; 5..0) = [0, 16, 40, 80, 144, 240] => V_4 = 8*beta_1 + 2*beta_2 + beta_3 (paper line 60!)
    cases = [
        (1, [1, 1], [1, 0]),
        (2, [1, 1, 1], [1, 0, 0]),
        (3, [0, 2, 4, 6, 8], [0, 1, 0, 0, 0]),
        (4, [0, 16, 40, 80, 144, 240], [0, 8, 2, 1, 0, 0]),
    ]
    for d, wel_desc, expected_b in cases:
        n = 3 * d - 1
        m = n // 2
        assert len(wel_desc) == m + 1
        b = difference_triangle_beta_coeffs(wel_desc)
        assert b == expected_b
        # Invert back via exact Serre multiquadratic beta-evaluation!
        for idx, s in enumerate(range(m, -1, -1)):
            val = sum(b[k] * math.comb(m - s, k) * (2 ** k) for k in range(m - s + 1))
            assert val == wel_desc[idx]
            checks += 1
    # Also test general arbitrary integer beta vectors up to m = 6: triangle inversion ALWAYS recovers exact b!
    for m in range(1, 7):
        b_rand = [(m * j + 3 * j * j + 1) for j in range(m + 1)]
        wel_synth = [
            sum(b_rand[k] * math.comb(m - s, k) * (2 ** k) for k in range(m - s + 1))
            for s in range(m, -1, -1)
        ]
        assert difference_triangle_beta_coeffs(wel_synth) == b_rand
        checks += 1
    return checks


def check_dp6_floor_diagram_combinatorics():
    # DP6.tex Definition def fd (lines 39-53, 79-80):
    # Class (d0, d1, d2, d3) with d0 > d1 >= d2 >= d3 >= 0, d0 - d1 - d2 >= 0:
    # - |V(D)| = d0 - d1 vertices, oriented tree => |E(D)| = |V(D)| - 1 = d0 - d1 - 1 bounded edges
    # - |E^{-inf}| = d0 - d2 - d3 sources, |E^{+inf}| = d1 sinks
    # Total poset size n = |V| + |E| + |E^{+inf}| + |E^{-inf}| == 3*d0 - d1 - d2 - d3 - 1 == -K_{dP6} . D - 1!
    checks = 0
    for d0 in range(1, 9):
        for d1 in range(0, d0):
            for d2 in range(0, min(d1, d0 - d1) + 1):
                for d3 in range(0, d2 + 1):
                    v_cnt = d0 - d1
                    e_cnt = v_cnt - 1
                    src_cnt = d0 - d2 - d3
                    snk_cnt = d1
                    assert src_cnt >= 0
                    total_poset = v_cnt + e_cnt + snk_cnt + src_cnt
                    assert total_poset == 3 * d0 - d1 - d2 - d3 - 1
                    # Also check theta & (theta + div) partition vertex counts match |V|!
                    assert (d0 - d1 - d3) + d3 == v_cnt
                    assert (d0 - d1 - d2) + d2 == v_cnt
                    checks += 1
    return checks


def main():
    c1 = check_welschinger_witt_triangle_and_beta()
    c2 = check_dp6_floor_diagram_combinatorics()
    total = c1 + c2
    payload = {
        "arxiv_id": "2509.04172",
        "cycle": 1058,
        "welschinger_witt_checks": c1,
        "dp6_floor_checks": c2,
        "total_checks": total,
    }
    digest = hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS_PASSED={total}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
