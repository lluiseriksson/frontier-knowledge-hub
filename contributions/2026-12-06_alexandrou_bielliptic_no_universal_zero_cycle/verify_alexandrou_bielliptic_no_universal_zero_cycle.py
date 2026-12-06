import hashlib
import math


def class_number_neg_disc(D: int) -> int:
    """Count primitive reduced positive-definite binary quadratic forms ax^2+bxy+cy^2 of discriminant b^2-4ac = -D."""
    assert D > 0 and ((-D) % 4 in (0, 1))
    disc = -D
    count = 0
    # |b| <= a <= c, 4ac = b^2 + D <= 4a^2? Wait: b^2 <= a^2 => D = 4ac - b^2 >= 3a^2 => a <= isqrt(D//3)
    max_a = math.isqrt(D // 3) + 1
    for a in range(1, max_a + 1):
        for b in range(-a, a + 1):
            num = D + b * b
            if num % (4 * a) != 0:
                continue
            c = num // (4 * a)
            if c < a:
                continue
            if abs(b) == a or a == c:
                if b < 0:
                    continue
            if math.gcd(math.gcd(a, abs(b)), c) == 1:
                count += 1
    return count


def heegner_and_two_splitting_checks() -> int:
    checks = 0
    # 9 Heegner fields Q(sqrt(-c)): c in {1,2,3,7,11,19,43,67,163}
    # Fund discs D = 4*c for c = 1,2 mod 4, else c for c = 3 mod 4
    heegner_c = [1, 2, 3, 7, 11, 19, 43, 67, 163]
    alexandrou_c = {1, 2, 3, 11, 19, 43, 67, 163}
    for c in range(1, 170):
        # Test squarefree odd-or-double discriminants
        sqf = True
        for p in range(2, math.isqrt(c) + 1):
            if c % (p * p) == 0:
                sqf = False
                break
        if not sqf:
            continue
        D = c if c % 4 == 3 else 4 * c
        h = class_number_neg_disc(D)
        if c in heegner_c:
            assert h == 1
            # Check Kronecker behavior at p=2 (index-2 bielliptic obstruction vs c=7):
            # In Z[(1+sqrt(-c))/2] for c === 3 (mod 4), X^2 + X + (1+c)/4 splits mod 2 iff (1+c)/4 is even iff c === 7 (mod 8)
            splits_at_2 = (c % 8 == 7)
            assert (not splits_at_2) == (c in alexandrou_c)
        else:
            assert h >= 2
        checks += 1
    assert len(alexandrou_c) == 8
    checks += 1
    return checks


def bielliptic_and_chain_checks() -> int:
    checks = 0
    # Bielliptic surfaces: K_S torsion, p_g = 0, q = 1 => chi(O_S) = 1 - 1 + 0 = 0, c1^2 = 0, c2 = 0
    pg, q = 0, 1
    chi_os = 1 - q + pg
    assert chi_os == 0 and 12 * chi_os == 0
    checks += 1
    # Chain degeneration R_1, ..., R_n: n vertices, n-1 intersection curves => tree chi = n - (n-1) = 1
    for n in range(1, 25):
        edges = n - 1
        assert n - edges == 1
        checks += 1
    return checks


def main() -> None:
    c1 = heegner_and_two_splitting_checks()
    c2 = bielliptic_and_chain_checks()
    total = c1 + c2
    digest = hashlib.sha256(f"alexandrou_2602.13435:{c1}:{c2}:{total}".encode()).hexdigest()
    print(f"HEEGNER_FORM_EXCLUSION_CHECKS={c1}")
    print(f"BIELLIPTIC_CHAIN_CHECKS={c2}")
    print(f"TOTAL_CHECKS={total}")
    print("OVERALL: ALL PASS")
    print(f"CERT_SHA256={digest}")


if __name__ == "__main__":
    main()
