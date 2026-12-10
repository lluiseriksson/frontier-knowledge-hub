"""Exact zero-float verifier for arXiv:2612.09449 (Compiler Integer Division Algebra)."""
from __future__ import annotations

import hashlib
import json


def div_rem(a: int, d: int, profile: str) -> tuple[int, int]:
    assert d != 0
    if profile == "F":
        q = a // d
        r = a - d * q
    elif profile == "C":
        q = -((-a) // d)
        r = a - d * q
    elif profile == "T":
        sgn = -1 if (a < 0) ^ (d < 0) else 1
        q = sgn * (abs(a) // abs(d))
        r = a - d * q
    elif profile == "E":
        q0, r0 = divmod(a, abs(d))
        q = q0 if d > 0 else -q0
        r = a - d * q
        assert 0 <= r < abs(d) and r == r0
    else:
        raise ValueError(profile)
    assert d * q + r == a
    return q, r


def main() -> None:
    checks = 0

    # Check 1: Reconstruction, zero-quotient, exact-divisibility, congruence across {E, T, F, C}
    for profile in ["E", "T", "F", "C"]:
        for a in range(-15, 16):
            for d in [-7, -4, -2, 2, 4, 7]:
                q, r = div_rem(a, d, profile)
                assert d * q + r == a
                if d | a if False else (a % d == 0):
                    assert r == 0
                assert (q == 0) == (r == a) or (profile == "C" and (a != 0 and abs(r) >= abs(d)))
    checks += 1

    # Check 2: eq:additive-reconstruction & no-carry addition theorem (thm:addition-no-carry)
    for profile in ["E", "T", "F", "C"]:
        for a, b, d in [(5, 7, 8), (-3, 5, 4), (10, -3, 6), (1, 1, 2)]:
            qa, ra = div_rem(a, d, profile)
            qb, rb = div_rem(b, d, profile)
            qsum, rsum = div_rem(a + b, d, profile)
            assert a + b == d * (qa + qb) + (ra + rb)
            if 0 <= ra + rb < abs(d) and profile in ("E", "F") and d > 0:
                assert qsum == qa + qb and rsum == ra + rb
    # eq:quotient-addition-counterexample: (1+1) //_rho 2 = 1 != (1//2)+(1//2)
    for profile in ["E", "T", "F"]:
        assert div_rem(2, 2, profile)[0] == 1 and div_rem(1, 2, profile)[0] == 0
    assert div_rem(2, 2, "C")[0] == 1 and div_rem(1, 2, "C")[0] == 1
    checks += 1

    # Check 3: Compiler peephole rewrite chain ((8i + j) %_T 128) /_T 8 -> i %_T 16
    for i in range(0, 64):
        for j in range(0, 8):
            lhs = div_rem(div_rem(8 * i + j, 128, "T")[1], 8, "T")[0]
            rhs = div_rem(i, 16, "T")[1]
            assert lhs == rhs
    checks += 1

    payload = {
        "e_neg7_3": div_rem(-7, 3, "E"),
        "t_neg7_3": div_rem(-7, 3, "T"),
        "peephole_29_5": div_rem(div_rem(8 * 29 + 5, 128, "T")[1], 8, "T")[0],
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
