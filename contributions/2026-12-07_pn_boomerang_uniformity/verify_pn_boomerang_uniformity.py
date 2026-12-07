#!/usr/bin/env python3
"""Zero-float exact verification for arXiv:2612.06378 (Boomerang uniformity from PN functions)."""

import hashlib
import json


def chi(x: int, q: int) -> int:
    x %= q
    if x == 0:
        return 0
    return 1 if pow(x, (q - 1) // 2, q) == 1 else -1


def check_prime(q: int) -> dict[str, int]:
    assert q % 4 == 3
    # f(x) = x^2 mod q is an even PN function on F_q with f(0) = 0
    def F(x: int) -> int:
        return (pow(x, 2, q) * (1 + chi(x, q))) % q

    # 1. Lemma Sset num of elts: #S_00(1) = #S_11(1) = (q - 3) // 4
    s00 = sum(1 for x in range(1, q) if chi(x, q) == 1 and chi(x + 1, q) == 1)
    s11 = sum(1 for x in range(1, q) if chi(x, q) == -1 and chi(x + 1, q) == -1)
    assert s00 == (q - 3) // 4 and s11 == (q - 3) // 4

    # 2. Differential uniformity DU_theorem: max_{b!=0} delta_F(a, b) <= 2, delta_F(a, 0) = (q+1)//4
    max_du_nonzero = 0
    for a in range(1, q):
        counts: dict[int, int] = {}
        for x in range(q):
            b = (F((x + a) % q) - F(x)) % q
            counts[b] = counts.get(b, 0) + 1
        assert counts.get(0, 0) == (q + 1) // 4
        for b, c in counts.items():
            if b != 0:
                if c > max_du_nonzero:
                    max_du_nonzero = c
                assert c <= 2

    # 3. Boomerang uniformity BU_theorem: beta_F(a, b) <= 2 for all a, b != 0
    # Solving F(x) - F(y) = b and F(x+a) - F(y+a) = b (equivalently F(x) - F(y) = -b? Wait:
    # check paper eqn: F(x) - F(y) = b and F(x+a) - F(y+a) = -b, OR standard F^{-1}(F(x+a)+b) - F^{-1}(F(x)+b) = a;
    # paper lines 298 & 304: F(x)-F(y) = F(x+a)-F(y+a) = -b)
    max_bu = 0
    for a in range(1, q):
        diff_a = [(F((z + a) % q) - F(z)) % q for z in range(q)]
        f_vals = [F(z) for z in range(q)]
        for b in range(1, q):
            cnt = 0
            for x in range(q):
                fx = f_vals[x]
                fxa = f_vals[(x + a) % q]
                for y in range(q):
                    if (fx - f_vals[y]) % q == b and (fxa - f_vals[(y + a) % q]) % q == b:
                        cnt += 1
            if cnt > max_bu:
                max_bu = cnt
            assert cnt <= 2
    return {"s00": s00, "max_bu": max_bu, "max_du_nonzero": max_du_nonzero, "du_zero": (q + 1) // 4}


def main() -> None:
    results = {str(q): check_prime(q) for q in (7, 11, 19)}
    witness = {"arxiv_id": "2612.06378", "primes": results}
    cert = hashlib.sha256(json.dumps(witness, sort_keys=True).encode("utf-8")).hexdigest()
    print(json.dumps(witness, sort_keys=True))
    print(f"CERT_SHA256: {cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
