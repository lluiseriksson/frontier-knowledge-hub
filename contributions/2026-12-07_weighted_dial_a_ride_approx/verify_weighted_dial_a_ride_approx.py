"""Exact zero-float verifier for arXiv:2612.06677 (Weighted Dial-a-Ride)."""
import hashlib
import json
from fractions import Fraction


def floyd_warshall_rational(n: int, ell: list[list[Fraction]]) -> list[list[Fraction]]:
    dist = [row[:] for row in ell]
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]
    return dist


def main() -> None:
    checks: dict[str, object] = {}

    # 1. Exact Taylor bounds for e^{-1/2} = sum_{k>=0} (-1)^k / (k! * 2^k)
    # Odd partial sum k=3 gives lower bound for e^{-1/2}; even k=4 gives upper bound
    # 1 - 1/2 + 1/8 - 1/48 < e^{-1/2} < 1 - 1/2 + 1/8 - 1/48 + 1/384
    s3 = Fraction(1) - Fraction(1, 2) + Fraction(1, 8) - Fraction(1, 48)  # 29/48
    s4 = s3 + Fraction(1, 384)  # 233/384
    assert s3 < s4
    lb_ratio = Fraction(1) - s4  # 151/384 (strictly lower bound for 1 - e^{-1/2})
    ub_ratio = Fraction(1) - s3  # 19/48 (strictly upper bound for 1 - e^{-1/2})
    assert Fraction(1, 5) < lb_ratio < ub_ratio < Fraction(2, 3) < Fraction(823, 824) < Fraction(1)
    checks["ratio_hierarchy"] = {
        "sbp_1_5": "1/5",
        "config_lb": str(lb_ratio),
        "config_ub": str(ub_ratio),
        "twochain": "2/3",
        "inapprox_cap": "823/824",
    }

    # 2. Non-metric symmetric direct travel times vs shortest-path distance d_{uv} <= ell_{uv}
    inf = Fraction(1000)
    ell = [
        [Fraction(0), Fraction(10), Fraction(2), Fraction(9)],
        [Fraction(10), Fraction(0), Fraction(3), Fraction(11)],
        [Fraction(2), Fraction(3), Fraction(0), Fraction(4)],
        [Fraction(9), Fraction(11), Fraction(4), Fraction(0)],
    ]
    dist = floyd_warshall_rational(4, ell)
    for i in range(4):
        assert dist[i][i] == 0
        for j in range(4):
            assert dist[i][j] == dist[j][i] <= ell[i][j]
            for k in range(4):
                assert dist[i][k] <= dist[i][j] + dist[j][k]
    # Note direct edge 0->1 has ell[0][1]=10 while detour via 2 has dist[0][1]=5
    assert dist[0][1] == Fraction(5) < ell[0][1]

    # Schedule duration eq:dur check: D_0->0 + sigma_0 + D_1->2 ...
    # Request a0: (0->1, sigma=6 >= 5), a1: (2->3, sigma=4 >= 4), deadline T=14
    total_dur = dist[0][0] + Fraction(6) + dist[1][2] + Fraction(4)
    assert total_dur == Fraction(13) <= Fraction(14)
    checks["detour_dist_01"] = str(dist[0][1])

    # 3. WEIGHTED-TWOCHAIN mod-3 residue omission preserves >= 2/3 of total revenue
    revenues = [Fraction(7), Fraction(3), Fraction(11), Fraction(2), Fraction(5), Fraction(13), Fraction(4)]
    classes = [sum((revenues[i] for i in range(len(revenues)) if i % 3 == r), Fraction(0)) for r in range(3)]
    kept = sum(classes) - min(classes)
    assert kept >= Fraction(2, 3) * sum(revenues)
    checks["twochain_mod3_kept"] = f"{kept}/{sum(revenues)}"

    digest = hashlib.sha256(json.dumps(checks, sort_keys=True).encode()).hexdigest()
    print("OVERALL: ALL PASS")
    print(f"CERT_SHA256: {digest}")


if __name__ == "__main__":
    main()
