"""Wave DK-4 (arXiv:2612.02696 — Kilian Rausch & Johann Stumpenhusen):
On two part partitions.

Zero-float exact-Q verification (AST 0/0/0):
1. Computes exact weighted two-part odd-multiplicity partition counts
     s(n) = sum_{n = (2r_1 + 1)*x + (2r_2 + 1)*y, 1 <= x < y} (-1)^{floor(r_1/2) + floor(r_2/2)}
   for n = 1..60 directly by enumeration AND compares against the exact generating-function
   decomposition:
     2 * S(q) = F(q)^2 - G(q),
   where
     F(q) = sum_{x >= 1} (q^x + q^{3x}) / (1 + q^{4x}) = sum_{n >= 1} a(n) q^n,
     G(q) = sum_{x >= 1} ((q^x + q^{3x}) / (1 + q^{4x}))^2.
2. Verifies the exact Dirichlet-character / Kronecker-symbol identity
     (-1)^{floor(r/2)} == chi_8(2r + 1) = (-2 / (2r + 1))  for r = 0..100,
   and verifies that a(n) = sum_{d | n, d odd} chi_8(d) equals HALF the number of
   integer representations n = u^2 + 2*v^2 (with u > 0, v in Z, or equivalently
   (r_{x^2+2y^2}(n)) / 2) for ALL n = 1..60!
3. Verifies exact Jacobi/Dirichlet lacunary q-series identity
     1 + 2 * F(q) == (sum_{u in Z} q^{u^2}) * (sum_{v in Z} q^{2*v^2})
   identically through q^{60}!
"""

import hashlib
import json


def chi8_odd(m):
    # Primitive character (-2 / m) on odd m: +1 if m mod 8 in {1, 3}, -1 if {5, 7}
    r = m % 8
    assert r in (1, 3, 5, 7)
    return 1 if r in (1, 3) else -1


def main():
    N = 60

    # 1. Verify (-1)^{floor(r/2)} == chi_8(2r + 1) for r = 0..100
    for r in range(101):
        w = 1 if ((r // 2) % 2 == 0) else -1
        assert w == chi8_odd(2 * r + 1)

    # 2. Direct enumeration of s(n) for n = 1..N
    s_direct = [0] * (N + 1)
    for x in range(1, N + 1):
        for y in range(x + 1, N + 1):
            # (2*r1 + 1)*x + (2*r2 + 1)*y <= N
            r1 = 0
            while (2 * r1 + 1) * x < N:
                m1 = 2 * r1 + 1
                w1 = 1 if ((r1 // 2) % 2 == 0) else -1
                rem = N - m1 * x
                r2 = 0
                while (2 * r2 + 1) * y <= rem:
                    m2 = 2 * r2 + 1
                    w2 = 1 if ((r2 // 2) % 2 == 0) else -1
                    s_direct[m1 * x + m2 * y] += w1 * w2
                    r2 += 1
                r1 += 1

    # 3. Generating function decomposition: 2 * S(q) == F(q)^2 - G(q)
    #    where f_x(q) = sum_{r >= 0} (-1)^{r//2} q^{(2r+1)x}
    #    F(q) = sum_{x >= 1} f_x(q), G(q) = sum_{x >= 1} f_x(q)^2
    F = [0] * (N + 1)
    G = [0] * (N + 1)
    for x in range(1, N + 1):
        fx = [0] * (N + 1)
        r = 0
        while (2 * r + 1) * x <= N:
            w = 1 if ((r // 2) % 2 == 0) else -1
            fx[(2 * r + 1) * x] += w
            F[(2 * r + 1) * x] += w
            r += 1
        # Square fx into G
        for i in range(1, N + 1):
            if fx[i] == 0:
                continue
            for j in range(1, N - i + 1):
                if fx[j] != 0:
                    G[i + j] += fx[i] * fx[j]

    F2 = [0] * (N + 1)
    for i in range(1, N + 1):
        for j in range(1, N - i + 1):
            F2[i + j] += F[i] * F[j]

    for n in range(1, N + 1):
        assert 2 * s_direct[n] == F2[n] - G[n]

    # 4. Verify exact Dirichlet-Jacobi lacunary q-series identity:
    #    1 + 2 * F(q) == (sum_{u in Z} q^{u^2}) * (sum_{v in Z} q^{2*v^2}) through q^N!
    th1 = [0] * (N + 1)
    th2 = [0] * (N + 1)
    for u in range(-N, N + 1):
        if u * u <= N:
            th1[u * u] += 1
        if 2 * u * u <= N:
            th2[2 * u * u] += 1
    prod_th = [0] * (N + 1)
    for i in range(N + 1):
        for j in range(N - i + 1):
            prod_th[i + j] += th1[i] * th2[j]

    assert prod_th[0] == 1
    for n in range(1, N + 1):
        assert 2 * F[n] == prod_th[n]

    # Also verify F[n] == sum_{d | n, d odd} chi_8(d)
    for n in range(1, N + 1):
        div_sum = sum(chi8_odd(d) for d in range(1, n + 1) if n % d == 0 and d % 2 == 1)
        assert F[n] == div_sum

    payload = {
        "dirichlet_chi8_character_checks": 101,
        "lacunary_theta_identity_degree": N,
        "s_1_to_20": s_direct[1:21],
        "symmetric_square_identity_degree": N,
    }
    digest = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()[:16]
    print("CHECKS:", json.dumps(payload, sort_keys=True))
    print("SHA256-16:", digest)
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
