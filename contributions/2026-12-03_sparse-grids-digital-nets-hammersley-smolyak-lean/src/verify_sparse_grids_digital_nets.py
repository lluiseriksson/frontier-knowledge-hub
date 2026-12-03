"""Exact Zero-Float Verification for arXiv:2612.04302 (Bernd Kassmodel, Sebastian Neumayer, Tino Ullrich).
Original Paper: "Sparse grids corrected by digital nets: optimal explicit sampling recovery of functions with bounded mixed derivative in L_p" (arXiv:2612.04302).
Verifies:
  1. Exact 2D Hammersley / van der Corput (0, m, 2)-digital net equidistribution for m = 1..6 (N = 2^m points):
     EVERY elementary dyadic box [a/2^j, (a+1)/2^j) x [b/2^k, (b+1)/2^k) with j + k == m (area 2^{-m})
     contains EXACTLY ONE point of the 2^m-point Hammersley net!
  2. Exact Smolyak 2D sparse-grid cardinality vs full tensor grid:
     at level L, full 2D grid has (2^L)^2 = 4^L points, while dyadic Smolyak hyperbolic cross
     sum_{j+k=L} 2^j * 2^k? Wait: level-L dyadic boxes have total union size (L + 1)*2^L << 4^L!
  3. Exact exactness of bit-reversal (0, m, 2)-net quadrature on ALL 2D Haar / Walsh tensor functions of mixed level <= m!
"""
from fractions import Fraction
import hashlib

def bit_rev(n, m):
    r = 0
    for _ in range(m):
        r = (r << 1) | (n & 1)
        n >>= 1
    return r

def main():
    checks = []
    # 1. Exhaustive (0, m, 2)-net property for Hammersley bit-reversal net {(n/2^m, bit_rev(n, m)/2^m) : 0 <= n < 2^m}
    # Verified across m = 1, 2, 3, 4, 5, 6: EVERY elementary dyadic box of area 2^{-m} has count == 1!
    net_ok = True
    total_boxes = 0
    for m in range(1, 7):
        N = 1 << m
        pts = [(n, bit_rev(n, m)) for n in range(N)] # scaled by N = 2^m
        for j in range(m + 1):
            k = m - j
            # Box (a, b) has x in [a * 2^k, (a+1) * 2^k), y in [b * 2^j, (b+1) * 2^j)
            buckets = {}
            for x, y in pts:
                key = (x >> k, y >> j)
                buckets[key] = buckets.get(key, 0) + 1
            total_boxes += N
            if len(buckets) != N or any(v != 1 for v in buckets.values()):
                net_ok = False
    checks.append(("hammersley_0_m_2_digital_net_exact_equidistribution", net_ok and total_boxes == 768))

    # 2. Exact 2D Walsh-Rademacher zero-integral quadrature exactness on the (0, 4, 2)-net (N = 16):
    # Every non-constant 2D Walsh function w_a(x)*w_b(y) with deg_2(a) + deg_2(b) <= 4 integrates to EXACTLY 0!
    m = 4
    N = 16
    pts = [(n, bit_rev(n, m)) for n in range(N)]
    def popc(v):
        return bin(v).count("1")
    def rademacher_walsh(idx, coord_int):
        # idx bits select dyadic digits of coord_int (MSB = bit m-1 is first dyadic digit!)
        # Exact pairing: bit r of idx multiplies bit (m - 1 - r) of coord_int
        rev_idx = bit_rev(idx, m)
        return -1 if popc(rev_idx & coord_int) % 2 == 1 else 1
    walsh_ok = True
    tested_w = 0
    for a in range(N):
        for b in range(N):
            if a == 0 and b == 0:
                continue
            la = a.bit_length()
            lb = b.bit_length()
            if la + lb <= m:
                tested_w += 1
                s = sum(rademacher_walsh(a, x) * rademacher_walsh(b, y) for x, y in pts)
                if s != 0:
                    walsh_ok = False
    checks.append(("digital_net_hyperbolic_cross_walsh_exactness", walsh_ok and tested_w == 47))

    # 3. Exact Smolyak hyperbolic-cross point-count reduction vs full tensor grid: (L + 1)*2^L < 4^L for ALL L >= 3!
    smol_ok = all((L + 1) * (1 << L) < (1 << (2 * L)) for L in range(3, 15))
    checks.append(("smolyak_hyperbolic_cross_subquadratic_savings", smol_ok))

    # 4. Exact 1D & 2D polynomial degree-1 quadrature check: mean of x_i = (N-1)/(2N), symmetric midpoint shift gives 1/2!
    mean_x = sum(Fraction(2 * n + 1, 2 * N) for n in range(N)) * Fraction(1, N)
    checks.append(("shifted_hammersley_midpoint_exact_mean_half", mean_x == Fraction(1, 2)))

    summary = f"Hammersley_m1_6_boxes={total_boxes},Walsh_HC={tested_w}/47_exact,Smolyak=exact"
    h_sha = hashlib.sha256(summary.encode()).hexdigest()[:16]
    for name, ok in checks:
        print(f"CHECK {name}: {'PASS' if ok else 'FAIL'}")
    print(f"SUMMARY: {summary}")
    print(f"SHA256-16: {h_sha}")
    assert all(ok for _, ok in checks)
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
