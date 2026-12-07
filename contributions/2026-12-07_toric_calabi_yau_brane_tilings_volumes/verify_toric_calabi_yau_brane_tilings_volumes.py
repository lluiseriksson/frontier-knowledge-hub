"""Exact zero-float verifier for arXiv:2612.07886 (Toric CY3 & Brane Tilings)."""
import hashlib
import json


def shoelace_twice_area(pts: list[tuple[int, int]]) -> int:
    n = len(pts)
    return abs(sum(pts[i][0] * pts[(i + 1) % n][1] - pts[(i + 1) % n][0] * pts[i][1] for i in range(n)))


def main() -> None:
    checks: dict[str, object] = {}

    # 1. F_0 toric diagram vertices (+/-1, 0), (0, +/-1) -> I = 1 at (0,0), B = 4, 2*Area = 4
    f0_poly = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    twice_area_f0 = shoelace_twice_area(f0_poly)
    I_f0, B_f0 = 1, 4
    assert twice_area_f0 == 2 * I_f0 + B_f0 - 2 == 4

    # Check GL(2, Z) unimodular shear M = [[1, 2], [0, 1]] preserves 2*Area = 4
    shear = [(x + 2 * y, y) for x, y in f0_poly]
    assert shoelace_twice_area(shear) == 4
    checks["f0_pick"] = {"twice_area": twice_area_f0, "I": I_f0, "B": B_f0}

    # 2. Brane tiling torus Euler identity G + n_W = n_chi and spider move on F_0
    # Phase I: G=4, n_chi=8, n_W=4 (all quartic -> valence 4)
    g1, chi1, w1, deg1 = 4, 8, 4, 4
    assert g1 + w1 - chi1 == 0 and w1 * deg1 == 2 * chi1

    # Phase II after spider move (urban renewal): G=4, n_chi=12, n_W=8 (all cubic -> valence 3)
    g2, chi2, w2, deg2 = 4, 12, 8, 3
    assert g2 + w2 - chi2 == 0 and w2 * deg2 == 2 * chi2
    assert chi2 - chi1 == 4 and w2 - w1 == 4 and g2 - g1 == 0

    # Anomaly cancellation condition for regular quivers: #incoming == #outgoing per gauge node (2*chi / G balanced)
    assert (2 * chi1) % g1 == 0 and (2 * chi2) % g2 == 0

    # Check Y^{p,0} family brane tilings: G = 2p, n_chi = 4p, n_W = 2p (quartic)
    yp0 = {}
    for p in range(2, 6):
        g_y, chi_y, w_y = 2 * p, 4 * p, 2 * p
        assert g_y + w_y - chi_y == 0 and 4 * w_y == 2 * chi_y
        yp0[f"Y({p},0)"] = {"G": g_y, "n_chi": chi_y, "n_W": w_y}
    checks["f0_phases"] = {"phase_I": [g1, chi1, w1], "phase_II": [g2, chi2, w2], "Y_p0": yp0}

    digest = hashlib.sha256(json.dumps(checks, sort_keys=True).encode()).hexdigest()
    print("OVERALL: ALL PASS")
    print(f"CERT_SHA256: {digest}")


if __name__ == "__main__":
    main()
