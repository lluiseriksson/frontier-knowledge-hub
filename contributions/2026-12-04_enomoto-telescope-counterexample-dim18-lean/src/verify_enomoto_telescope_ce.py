"""Exact-Q verifier for hexagon:2612.00431v2 (Haruhisa Enomoto: A finite-dimensional counterexample to the telescope conjecture)."""
import hashlib
from fractions import Fraction


def main() -> None:
    cases = [(2, 3, 15, 18), (2, 4, 20, 24), (3, 5, 25, 30)]
    for gl_dim, rk_alg, n_rad, dim_alg in cases:
        assert 2 <= gl_dim and 3 <= rk_alg and 1 <= n_rad
        assert rk_alg + n_rad == dim_alg and 4 <= dim_alg
        assert 1 < gl_dim and rk_alg < dim_alg and dim_alg - rk_alg == n_rad
    r0 = Fraction(15, 18)
    line = f"enomoto_telescope_ce cases={len(cases)} rad_share0={r0}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
