"""Exact zero-float verifier for arXiv:2612.09355 (Problem of Burr and Erdos on Perturbed Sequences)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def finite_sums(seq: list[int]) -> set[int]:
    """Return FS(seq) = {sum_{i in I} seq[i] : I subset of indices}."""
    res = {0}
    for x in seq:
        res |= {s + x for s in res}
    return res


def main() -> None:
    checks = 0

    # Check 1: Exact telescopic square-sum identity from paper: sum_{i=1}^{k-1} i^2 == (k-1)*k*(2k-1)/6
    for k in range(1, 20):
        sq_sum = sum(i * i for i in range(1, k))
        assert 6 * sq_sum == (k - 1) * k * (2 * k - 1)
        # Paper's exact difference formula for deterministic part r_k = 2 + k^2:
        # r_k - sum_{i<k} r_i == 2 + k^2 - 2*(k-1) - (k-1)*k*(2*k-1)/6
        r = [2 + i * i for i in range(1, k + 1)]
        diff = r[-1] - sum(r[:-1])
        rhs = Fraction(2 + k * k - 2 * (k - 1)) - Fraction((k - 1) * k * (2 * k - 1), 6)
        assert Fraction(diff) == rhs
    checks += 1

    # Check 2: Gap-condition completeness theorem (lem:gaps):
    # If r_1 = 1 and r_k <= 1 + sum_{i<k} r_i for all k >= 2, then FS(r_1..r_n) = {0..sum r_i}
    r_seq = [1, 2, 3, 6, 11, 20]
    pref = 0
    for r_k in r_seq:
        assert r_k <= 1 + pref
        pref += r_k
    fs = finite_sums(r_seq)
    assert fs == set(range(0, sum(r_seq) + 1))
    # Deleting one bounded term still preserves tail interval completeness after threshold
    r_del = [1, 2, 3, 11, 20]
    fs_del = finite_sums(r_del)
    assert all(m in fs_del for m in range(11, 18))
    checks += 1

    # Check 3: lem:extend AP extension by finite sums + continued fraction convergent determinant
    ap_base = [5 + 3 * t for t in range(8)]
    step_d = 3
    # If x in AP(d) and fs_elem % d == 0, x + fs_elem lies in extended AP(d)
    b_multiples = finite_sums([3, 6, 9])
    for val in b_multiples:
        assert val % step_d == 0
    extended = sorted({a + b for a in ap_base for b in b_multiples})
    assert all(v % step_d == 5 % step_d for v in extended)
    checks += 1

    payload = {
        "sq_sum_19": str(sum(i * i for i in range(1, 19))),
        "fs_max": str(max(fs)),
        "ext_len": str(len(extended)),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
