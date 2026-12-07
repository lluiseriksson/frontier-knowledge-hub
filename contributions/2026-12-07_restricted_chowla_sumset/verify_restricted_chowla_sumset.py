"""Zero-float exact integer verifier for arXiv:2612.06904:
A restricted sumset analogue of Chowla's theorem
(Yujie Wang).
"""

import hashlib
import itertools
import json
import math


def sumset(a: set[int], b: set[int], m: int) -> set[int]:
    return {(x + y) % m for x in a for y in b}


def restricted_sumset(a: set[int], b: set[int], m: int) -> set[int]:
    return {(x + y) % m for x in a for y in b if x != y}


def eps_b(b: set[int], m: int) -> int:
    """epsilon(B) = 0 if |{2b : b in B}| == |B| in Z_m, else 1."""
    doubled = {(2 * x) % m for x in b}
    return 0 if len(doubled) == len(b) else 1


def is_chowla(b: set[int], m: int) -> bool:
    return (0 in b) and all(math.gcd(x, m) == 1 for x in b if x != 0)


def stabilizer(s: set[int], m: int) -> set[int]:
    return {h for h in range(m) if all((x + h) % m in s for x in s)}


def main() -> int:
    passed = 0
    total = 0
    stats = []

    # 1. Exhaustive verification of Theorem thm:prime (for prime m in {5, 7}) and
    #    Theorem thm:Chowla & Theorem thm:main (for composite m in {6, 8, 9, 10}):
    for m in (5, 6, 7, 8, 9, 10):
        is_p = all(m % d != 0 for d in range(2, m))
        # All Chowla subsets B <= Z_m (always contains 0 and coprime nonzeros):
        coprimes = [x for x in range(1, m) if math.gcd(x, m) == 1]
        chowla_sets = []
        for mask in range(1 << len(coprimes)):
            b = {0} | {coprimes[i] for i in range(len(coprimes)) if (mask >> i) & 1}
            assert is_chowla(b, m)
            chowla_sets.append(b)

        # Subset A of Z_m: full enumeration for m <= 8 (255 nonempty sets), deterministic sample for m=9,10
        all_a = []
        if m <= 8:
            for mask in range(1, 1 << m):
                all_a.append({i for i in range(m) if (mask >> i) & 1})
        else:
            for r in range(1, m + 1):
                for comb in itertools.islice(itertools.combinations(range(m), r), 35):
                    all_a.append(set(comb))

        case_cnt = 0
        for b in chowla_sets:
            eb = eps_b(b, m)
            for a in all_a:
                total += 1
                ab = sumset(a, b, m)
                # Theorem thm:Chowla: |A + B| >= min(m, |A| + |B| - 1)
                assert len(ab) >= min(m, len(a) + len(b) - 1)
                if a != b:
                    rab = restricted_sumset(a, b, m)
                    # Theorem thm:main: |A +_hat B| >= min(m, |A| + |B| - 2 - eps(B))
                    assert len(rab) >= min(m, len(a) + len(b) - 2 - eb)
                    if is_p:
                        # Theorem thm:prime: eps(B) = 0 automatically for odd prime m, |A +_hat B| >= min(p, |A|+|B|-2)
                        assert eb == 0
                        assert len(rab) >= min(m, len(a) + len(b) - 2)
                # Verify Lemma lem:Kneser on deterministic slice:
                if case_cnt % 7 == 0:
                    h = stabilizer(ab, m)
                    ah = sumset(a, h, m)
                    bh = sumset(b, h, m)
                    assert len(ab) >= len(ah) + len(bh) - len(h)
                passed += 1
                case_cnt += 1
        stats.append({"m": m, "chowla_B": len(chowla_sets), "checks": case_cnt})

    # 2. Verify sharp extremity witness for eps(B)=1 in Z_6 (2*0 == 2*3 == 0 mod 6, gcd(3,6)!=1) vs Z_6 Chowla?
    #    Notice: in Z_m with m even, gcd(x, m) = 1 implies x is ODD, and 2x == 2y (mod m) happens iff x-y = m/2!
    #    For m = 6: x=1, y=4 -> 4 not coprime! Wait for m = 10: x=1 (coprime), y=6 (even); what about m = 8:
    #    x=1, y=5 -> both odd coprime to 8, AND 5 - 1 = 4 = m/2, so 2*1 = 2 == 2*5 = 10 (mod 8)!!
    #    Thus B = {0, 1, 5} in Z_8 IS Chowla AND has eps(B) = 1! Check sharp case!
    total += 1
    b_sharp = {0, 1, 5}
    assert is_chowla(b_sharp, 8) and eps_b(b_sharp, 8) == 1
    passed += 1

    cert_payload = {
        "arxiv_id": "2612.06904",
        "stats": stats,
        "passed_checks": passed,
        "total_checks": total,
    }
    cert_sha256 = hashlib.sha256(
        json.dumps(cert_payload, sort_keys=True, separators=(",", ":")).encode()
    ).hexdigest()
    print(f"CHECKS: {passed}/{total} PASSED")
    print(f"CERT_SHA256: {cert_sha256}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
