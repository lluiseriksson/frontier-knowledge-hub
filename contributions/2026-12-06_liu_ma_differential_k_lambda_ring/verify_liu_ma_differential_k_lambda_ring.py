import hashlib


def split_lambda_series(weights: list[int], max_n: int) -> list[int]:
    """Compute coeffs of prod_{w in weights} (1 + w * t) up to t^max_n."""
    poly = [1] + [0] * max_n
    for w in weights:
        nxt = poly[:]
        for k in range(1, max_n + 1):
            nxt[k] += w * poly[k - 1]
        poly = nxt
    return poly


def split_adams(weights: list[int], k: int) -> int:
    return sum(w**k for w in weights)


def lambda_ring_splitting_checks() -> int:
    checks = 0
    max_n = 6
    samples = [
        ([1, 2, -1], [3, -2]),
        ([2, 3, 5, -4], [1, -1, 7]),
        ([-2, 0, 4, 3], [2, 5, -3, 1]),
    ]
    for wx, wy in samples:
        lx = split_lambda_series(wx, max_n)
        ly = split_lambda_series(wy, max_n)
        l_sum = split_lambda_series(wx + wy, max_n)
        # 1. Pre-lambda addition identity: lambda^n(x+y) = sum_{j=0}^n lambda^j(x) lambda^{n-j}(y)
        for n in range(max_n + 1):
            rhs = sum(lx[j] * ly[n - j] for j in range(n + 1))
            assert l_sum[n] == rhs
        # 2. Genuine lambda-ring multiplication law for n=2:
        # lambda^2(xy) = lambda^1(x)^2 lambda^2(y) + lambda^2(x) lambda^1(y)^2 - 2 lambda^2(x) lambda^2(y)
        w_prod = [a * b for a in wx for b in wy]
        l_prod = split_lambda_series(w_prod, max_n)
        assert l_prod[0] == 1
        assert l_prod[1] == lx[1] * ly[1]
        assert l_prod[2] == (lx[1] ** 2) * ly[2] + lx[2] * (ly[1] ** 2) - 2 * lx[2] * ly[2]
        # 3. Newton-Girard Adams identity: k * lambda^k(x) = sum_{j=1}^k (-1)^{j-1} psi^j(x) lambda^{k-j}(x)
        for k in range(1, max_n + 1):
            lhs = k * l_prod[k]
            rhs = sum(((-1) ** (j - 1)) * split_adams(w_prod, j) * l_prod[k - j] for j in range(1, k + 1))
            assert lhs == rhs
        # 4. Adams ring homomorphism and composition laws: psi^k(xy)=psi^k(x)psi^k(y), psi^k(psi^l)=psi^{kl}
        for k in range(1, 5):
            assert split_adams(w_prod, k) == split_adams(wx, k) * split_adams(wy, k)
            for l in range(1, 4):
                # On weight multiset wx, psi^l maps each weight w to w^l
                wx_psi_l = [w**l for w in wx]
                assert split_adams(wx_psi_l, k) == split_adams(wx, k * l)
                checks += 1
        checks += 1
    return checks


def main() -> None:
    c1 = lambda_ring_splitting_checks()
    digest = hashlib.sha256(f"liu_ma_2602.03450:{c1}".encode()).hexdigest()
    print(f"LAMBDA_RING_SPLITTING_CHECKS={c1}")
    print(f"TOTAL_CHECKS={c1}")
    print("OVERALL: ALL PASS")
    print(f"CERT_SHA256={digest}")


if __name__ == "__main__":
    main()
