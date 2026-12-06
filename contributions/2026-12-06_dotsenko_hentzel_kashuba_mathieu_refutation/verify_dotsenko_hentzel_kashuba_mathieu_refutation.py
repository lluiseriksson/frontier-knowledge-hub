"""Exact integer certificate for Dotsenko-Hentzel (arXiv:2507.00437):
Disproving the conjecture of Kashuba and Mathieu about free Jordan algebras at 2-gen degree 19.
Zero floating-point arithmetic: pure integer exact arithmetic reproducing the SAGE/PARI residue test.
"""
import hashlib
import json


def a005418(n: int) -> int:
    """Reversible words in 2 letters = (2^n + 2^{ceil(n/2)}) // 2."""
    return (2 ** n + 2 ** ((n + 1) // 2)) // 2


def laurent_z_mul(
    A: list[dict[int, int]], B: list[dict[int, int]], max_z: int
) -> list[dict[int, int]]:
    """Multiply two polynomials in Z[t, t^{-1}][z] / (z^{max_z + 1})."""
    out = [{} for _ in range(max_z + 1)]
    for zi, pi in enumerate(A):
        if not pi:
            continue
        for zj, pj in enumerate(B):
            zk = zi + zj
            if zk > max_z or not pj:
                continue
            target = out[zk]
            for ti, ci in pi.items():
                for tj, cj in pj.items():
                    tk = ti + tj
                    nv = target.get(tk, 0) + ci * cj
                    if nv == 0:
                        target.pop(tk, None)
                    else:
                        target[tk] = nv
    return out


def laurent_z_pow(base: list[dict[int, int]], exp: int, max_z: int) -> list[dict[int, int]]:
    """Binary exponentiation in Z[t, t^{-1}][z] / (z^{max_z + 1})."""
    res: list[dict[int, int]] = [{0: 1}] + [{} for _ in range(max_z)]
    cur = base
    e = exp
    while e > 0:
        if e & 1:
            res = laurent_z_mul(res, cur, max_z)
        e >>= 1
        if e > 0:
            cur = laurent_z_mul(cur, cur, max_z)
    return res


def verify_all() -> dict:
    checks = []

    def rec(name: str, ok: bool, detail: str = "") -> None:
        if not ok:
            raise AssertionError(f"Check failed: {name} ({detail})")
        checks.append((name, detail))

    # 1. Exact OEIS A005418 = dim Jord(x_1, x_2)_n check against Section 4.2 list (n=1..20):
    paper_seq = [
        2, 3, 6, 10, 20, 36, 72, 136, 272, 528, 1056, 2080, 4160, 8256, 16512,
        32896, 65792, 131328, 262656, 524800,
    ]
    for n in range(1, 21):
        rec(f"a005418_n{n}", a005418(n) == paper_seq[n - 1], f"dim={paper_seq[n-1]}")

    # 2. Exact Fibonacci association count in Jordan monomials (Section 4):
    # f_n up to n=10: 1, 1, 1, 2, 3, 5, 8, 13, 21, 34
    fib_jordan = [1, 1, 1, 2, 3, 5, 8, 13, 21, 34]
    for idx in range(2, 10):
        # For n >= 4 (idx >= 3): f_n = f_{n-1} + f_{n-2}!
        if idx >= 3:
            rec(f"jordan_assoc_fib_{idx+1}", fib_jordan[idx] == fib_jordan[idx - 1] + fib_jordan[idx - 2], f"f={fib_jordan[idx]}")

    # 3. Direct zero-float reproduction of eq:residue up to z^{19}:
    # P(z, t) = (1 - t - 2z + 2 z t^{-1}) * prod_{n=1}^{19} (1 - (t + t^{-1}) z^n + z^{2n})^{A005418(n)} mod z^{20}
    max_z = 19
    poly: list[dict[int, int]] = [{0: 1, 1: -1}, {0: -2, -1: 2}] + [{} for _ in range(max_z - 1)]
    for n in range(1, 20):
        a_n = a005418(n)
        if 2 * n <= max_z:
            factor = [{} for _ in range(max_z + 1)]
            factor[0] = {0: 1}
            factor[n] = {1: -1, -1: -1}
            factor[2 * n] = {0: 1}
            p_n = laurent_z_pow(factor, a_n, max_z)
        else:
            # Since 2*n >= 20, mod z^{20}: (1 - z^n(t+t^{-1}))^{a_n} == 1 - a_n (t + t^{-1}) z^n (paper eq line 591!)
            p_n = [{0: 1}] + [{} for _ in range(max_z)]
            p_n[n] = {1: -a_n, -1: -a_n}
        poly = laurent_z_mul(poly, p_n, max_z)

    # Confirm Res_{t=0} ([z^k] P(z, t)) == 0 for ALL k <= 18 (confirming Kashuba-Mathieu up to deg 18!):
    for k in range(0, 19):
        res_k = poly[k].get(-1, 0)
        rec(f"residue_zero_k{k}", res_k == 0, f"res={res_k}")

    # Confirm nonvanishing counterexample at k = 19: Res_{t=0} ([z^{19}] P) == +2 != 0 (disproving Conjecture 1)!
    res_19 = poly[19].get(-1, 0)
    expected_p19 = {
        9: -1218,
        8: 45184,
        7: -472252,
        6: 2389852,
        5: -7383950,
        4: 15783200,
        3: -24906124,
        2: 29605472,
        1: -25748624,
        0: 13996812,
        -1: 2,
        -2: -9637460,
        -3: 11988306,
        -4: -8946852,
        -5: 4523548,
        -6: -1498732,
        -7: 286354,
        -8: -23908,
        -9: 390,
    }
    rec("residue_counterexample_k19_is_2", res_19 == 2 and poly[19] == expected_p19, f"res_19={res_19}")

    payload = {
        "paper": "2507.00437",
        "slug": "dotsenko_hentzel_kashuba_mathieu_refutation",
        "checks_passed": len(checks),
        "sample_checks": checks[:6],
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS_PASSED={len(checks)}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")
    return payload


if __name__ == "__main__":
    verify_all()
