from fractions import Fraction
import hashlib
import math


def cy_boundary_lattice_and_inclusion_exclusion_checks() -> int:
    # Standard m-simplex k*Delta_m = {x in Z^m_{>=0} : sum x_i <= k}
    # # (k * Delta_m cap Z^m) = binom(k + m, m)
    # # (int(k * Delta_m) cap Z^m) = binom(k - 1, m) for k >= 1 (0 if k <= m)
    # Boundary # (k * dDelta_m cap Z^m) = binom(k + m, m) - max(0, binom(k - 1, m))
    # Inclusion-exclusion over m+1 facets (each l-intersection for 1 <= l <= m is a (m-l)-simplex k*Delta_{m-l}, and for l = m+1 is empty!):
    # Actually for l <= m, the intersection of l distinct facets of simplex Delta_m is Delta_{m-l}! (Empty for l=m+1).
    checks = 0
    for m, hilb_fn in [
        (2, lambda k: Fraction(3 * k)),
        (3, lambda k: Fraction(2 * k * k + 2)),
        (4, lambda k: Fraction(5 * k**3 + 25 * k, 6)),
    ]:
        for k in range(1, 13):
            total_pts = math.comb(k + m, m)
            interior_pts = math.comb(k - 1, m) if k - 1 >= m else 0
            bdry_pts = total_pts - interior_pts

            # Formula from inclusion-exclusion (Euler class in K-theory 1 - prod L_i^*)
            inc_exc = sum(
                ((-1) ** (l + 1)) * math.comb(m + 1, l) * math.comb(k + m - l, m - l)
                for l in range(1, m + 1)
            )
            assert bdry_pts == inc_exc
            assert Fraction(bdry_pts) == hilb_fn(k)
            checks += 1

    # Direct brute-force coordinate enumeration for small (m, k) verifying boundary points literally equal formula
    for k in range(1, 8):
        pts_m2 = [
            (x, y)
            for x in range(k + 1)
            for y in range(k + 1 - x)
            if x == 0 or y == 0 or (x + y == k)
        ]
        assert len(pts_m2) == 3 * k
        checks += 1
    for k in range(1, 6):
        pts_m3 = [
            (x, y, z)
            for x in range(k + 1)
            for y in range(k + 1 - x)
            for z in range(k + 1 - x - y)
            if x == 0 or y == 0 or z == 0 or (x + y + z == k)
        ]
        assert len(pts_m3) == 2 * k * k + 2
        checks += 1
    return checks


def ahat_reciprocal_series_checks() -> int:
    # Theorem bdp: 1/Ahat(x) = sinh(x/2)/(x/2) = sum_{j>=0} x^{2j} / (2^{2j} * (2j+1)!)
    # Verify exact rational series Ahat(x) = sum c_{2j} x^{2j} is the formal multiplicative inverse of 1/Ahat(x)
    half_deg = 6  # up to x^12
    inv_ahat = [Fraction(1, (2 ** (2 * j)) * math.factorial(2 * j + 1)) for j in range(half_deg + 1)]
    ahat = [Fraction(0)] * (half_deg + 1)
    ahat[0] = Fraction(1)
    for k in range(1, half_deg + 1):
        s = sum(ahat[i] * inv_ahat[k - i] for i in range(k))
        ahat[k] = -s
    for k in range(half_deg + 1):
        prod = sum(ahat[i] * inv_ahat[k - i] for i in range(k + 1))
        assert prod == (Fraction(1) if k == 0 else Fraction(0))
    assert ahat[1] == Fraction(-1, 24)
    assert ahat[2] == Fraction(7, 5760)
    assert ahat[3] == Fraction(-31, 967680)
    return half_deg + 1


def main() -> None:
    c1 = cy_boundary_lattice_and_inclusion_exclusion_checks()
    c2 = ahat_reciprocal_series_checks()
    total = c1 + c2
    digest = hashlib.sha256(f"weitsman_2601.02176:{c1}:{c2}:{total}".encode()).hexdigest()
    print(f"CY_LATTICE_BOUNDARY_CHECKS={c1}")
    print(f"AHAT_SERIES_CHECKS={c2}")
    print(f"TOTAL_CHECKS={total}")
    print("OVERALL: ALL PASS")
    print(f"CERT_SHA256={digest}")


if __name__ == "__main__":
    main()
