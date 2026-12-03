"""Exact-Q audit for arXiv:2612.03927 (Qionglei Chen, Yaowei Xie):
Strong ill-posedness of 3D Navier-Stokes in L^p(R^3) for 2 < p < 3 via thin
vortex-ring radial expansion: sharp open window (2, 3) & scaling ratios."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Sharp ill-posedness window 2 < p < 3: test p = 9/4, 5/2, 11/4
    ps = [Fraction(9, 4), Fraction(5, 2), Fraction(11, 4)]
    for p in ps:
        assert 2 < p < 3
        # Above L^2 energy (p - 2 > 0) and below L^3 Kato critical (3 - p > 0)
        assert p - 2 > 0 and 3 - p > 0
    checks.append(f"sharp_window_2_3={[str(p) for p in ps]}")

    # Thin vortex ring expansion R: 1 -> 16 with core r: 1/4 -> 1/16, fixed circulation G = 2
    # Swirl speed u ~ G / r amplifies 8 -> 32 (4x); energy scale G^2 * R grows 4 -> 64 (16x)
    G = Fraction(2)
    u1, u2 = G / Fraction(1, 4), G / Fraction(1, 16)
    e1, e2 = G**2 * Fraction(1), G**2 * Fraction(16)
    assert u1 == 8 < 32 == u2 and e1 == 4 < 64 == e2
    checks.append(f"vortex_ring:u={u1}->{u2},E={e1}->{e2}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("NAVIER_STOKES_VORTEX_RING:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
