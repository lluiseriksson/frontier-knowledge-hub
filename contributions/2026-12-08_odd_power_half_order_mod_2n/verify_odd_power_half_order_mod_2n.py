"""Zero-float exact verification for arXiv:2612.10539:
On some congruence with applications to exponential sums, II (Soon-Mo Jung).
"""

import hashlib


def mult_order_mod(g: int, mod: int) -> int:
    cur = g % mod
    k = 1
    while cur != 1:
        cur = (cur * g) % mod
        k += 1
    return k


def v2(w: int) -> int:
    assert w != 0
    c = 0
    x = abs(w)
    while x % 2 == 0:
        x //= 2
        c += 1
    return c


def eval_cyclotomic_2n_zero(exps: list[int], n: int) -> bool:
    """Exact check whether sum_{e in exps} zeta_{2^n}^e == 0 inside Q[x]/(x^{2^{n-1}} + 1)."""
    half = 1 << (n - 1)
    coeffs = [0] * half
    mod = 1 << n
    for e in exps:
        r = e % mod
        if r < half:
            coeffs[r] += 1
        else:
            coeffs[r - half] -= 1
    return all(c == 0 for c in coeffs)


def main() -> None:
    checks = 0
    lines: list[str] = []

    # 1. Exhaustive Theorem 2.6 & Theorem 2.7 check across n in 3..7 and odd g in [-63, 63]
    for n in range(3, 8):
        mod = 1 << n
        half = 1 << (n - 1)
        for g in range(-63, 64, 2):
            if g % mod == 1 or g in (-1, 1):
                continue
            om = mult_order_mod(g, mod)
            # om is a power of 2 dividing 2^{n-2}, and om >= 2
            assert om >= 2 and (om & (om - 1)) == 0
            assert (1 << (n - 2)) % om == 0
            half_pow = pow(g, om // 2, mod)
            gm = g % mod
            if gm == mod - 1:
                assert half_pow == mod - 1 and om == 2
            elif gm == half - 1:
                assert half_pow == half - 1 and om == 2
            else:
                assert half_pow == half + 1

            # Check Theorem 2.7 exact order formula
            if g % 4 == 1:
                d = v2(g - 1)
                exp_om = 1 if n <= d else (1 << (n - d))
            else:
                d = v2(g + 1)
                exp_om = 2 if n <= d + 1 else (1 << (n - d))
            assert om == exp_om
            checks += 2
    lines.append("thm26_27_exhaustive_n3_7=True")

    # 2. Revised erratum counterexample from Remark 1 / Lemma 3: g=7, n=4 -> omega_7(16) = 2 != 4*omega_7(4) = 8
    assert mult_order_mod(7, 16) == 2
    assert mult_order_mod(7, 4) == 2
    assert mult_order_mod(7, 16) != 4 * mult_order_mod(7, 4)
    checks += 3

    # 3. Complete exponential sum vanishing in Q[zeta_{2^n}] via half-order pairing!
    # For odd g != 1 mod 2^n where half_pow == 2^{n-1} + 1 (or -1 with odd exponent),
    # Notice if half_pow = 2^{n-1} + 1, then zeta^{2^{n-1} + 1} = -zeta when exponent is odd!
    # Specifically for any odd w (v2(w) = 0) and g != +-1 mod 2^n with half_pow = 2^{n-1}+1:
    # Pairing g^k + g^{k + om/2} multiplies angle by e^{pi i * w * g^k} = -1 (exact cancellation!).
    vanished = 0
    for n in [3, 4, 5]:
        mod = 1 << n
        for g in [3, 5, 11, 13, 21]:
            if g % mod == 1 or g % mod == mod - 1:
                continue
            om = mult_order_mod(g, mod)
            half_pow = pow(g, om // 2, mod)
            for w in [1, 3, 5]:
                exps = [(w * pow(g, k, mod)) % mod for k in range(1, om + 1)]
                is_zero = eval_cyclotomic_2n_zero(exps, n)
                if half_pow == (1 << (n - 1)) + 1 and (w % 2 == 1):
                    assert is_zero
                    vanished += 1
                checks += 1
    assert vanished >= 10
    lines.append(f"exact_cyclotomic_vanishing={vanished}")

    # 4. Lemma 2 congruence test: k*(k+1) divisible by 2^{n-2} with 0 <= k < 2^{n-2} implies k in {0, 2^{n-2}-1}
    for n in range(3, 8):
        q = 1 << (n - 2)
        sols = [k for k in range(q) if (k * (k + 1)) % q == 0]
        assert sols == [0, q - 1]
        checks += 1

    cert = "\n".join(lines).encode("utf-8")
    cert_sha = hashlib.sha256(cert).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
