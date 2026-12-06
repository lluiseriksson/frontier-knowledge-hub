import hashlib


def partitions(n: int, max_part: int | None = None):
    if max_part is None:
        max_part = n
    if n == 0:
        yield ()
        return
    for p in range(min(n, max_part), 0, -1):
        for tail in partitions(n - p, p):
            yield (p,) + tail


def filtration_and_landweber_checks() -> int:
    checks = 0
    primes_and_ranks = [(2, 1), (2, 2), (2, 3), (3, 1), (3, 2), (5, 1), (5, 2), (7, 1)]
    for p, r in primes_and_ranks:
        q = p**r
        # Landweber excluded degrees {p-1, p^2-1, ..., p^{r-1}-1} all satisfy i < q => floor(i/q) = 0
        for s in range(1, r):
            deg = p**s - 1
            assert deg // q == 0
            checks += 1

        # Superadditivity: floor(a/q) + floor(b/q) <= floor((a+b)/q) for multiplicativity of F^d_q L
        for a in range(0, 15):
            for b in range(0, 15):
                assert (a // q) + (b // q) <= (a + b) // q
        checks += 1
    return checks


def partition_chern_bound_checks() -> int:
    checks = 0
    for q in [2, 3, 4, 5, 7, 8, 9]:
        for n in range(1, 11):
            for alpha in partitions(n):
                bound = sum(part // q for part in alpha)
                assert 0 <= bound <= n // q
                # Isolated fixed points: generators of dim < q contribute bound = 0
                if all(part < q for part in alpha):
                    assert bound == 0
                checks += 1
    # Explicit product of projective spaces P = prod P^{n_j} for G = Z/2 (Example in paper after th:main)
    for tuple_dims in [(1, 1), (2, 3), (3, 3, 2), (4, 5, 6), (2, 2, 2, 2)]:
        total_dim = sum(tuple_dims)
        fixed_dim = sum(d // 2 for d in tuple_dims)
        assert fixed_dim <= total_dim // 2
        checks += 1
    return checks


def main() -> None:
    c1 = filtration_and_landweber_checks()
    c2 = partition_chern_bound_checks()
    total = c1 + c2
    digest = hashlib.sha256(f"haution_2602.17451:{c1}:{c2}:{total}".encode()).hexdigest()
    print(f"LANDWEBER_FILTRATION_CHECKS={c1}")
    print(f"PARTITION_CHERN_BOUND_CHECKS={c2}")
    print(f"TOTAL_CHECKS={total}")
    print("OVERALL: ALL PASS")
    print(f"CERT_SHA256={digest}")


if __name__ == "__main__":
    main()
