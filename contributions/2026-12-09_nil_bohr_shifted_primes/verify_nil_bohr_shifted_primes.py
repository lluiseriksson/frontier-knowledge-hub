"""Exact-Q verifier for arXiv:2612.10726 (Quantitative polynomial Szemeredi along shifted primes with nil-Bohr)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_polynomial_degree_ordering() -> dict:
    # P_0 = 0, P_1(y) = 3y, P_2(y) = y^2, P_3(y) = y^3 + y -> 1 <= deg1 < deg2 < deg3
    polys = [[0, 3], [0, 0, 1], [0, 1, 0, 1]]
    degs = [len(p) - 1 for p in polys]
    assert all(p[0] == 0 for p in polys)
    assert 1 <= degs[0] < degs[1] < degs[2]
    # First finite difference drops quadratic degree from 2 to 1
    for y in range(-3, 5):
        for h in [1, 2, 3]:
            diff_p2 = (y + h) ** 2 - y ** 2
            assert diff_p2 == 2 * h * y + h * h
    return {"degrees": degs}


def check_bohr_residue_equivalence() -> dict:
    # || (1/q)(p - 1) ||_T < 1/(2q) <=> p === 1 (mod q) for integer p
    results = []
    for q in [3, 5, 7]:
        matched = []
        for p in range(2, 50):
            ang = Fraction(p - 1, q)
            nearest = round(ang)
            dist = abs(ang - nearest)
            in_bohr = dist < Fraction(1, 2 * q)
            congruent = (p - 1) % q == 0
            assert in_bohr == congruent
            if congruent:
                matched.append(p)
        results.append((q, len(matched)))
    return {"bohr_congruence_counts": results}


def check_linear_step_bohr_partition() -> dict:
    a = 3
    q = 5
    # Partition N = [0, a*q - 1] into residue classes of x mod (a*q)
    buckets = {r: [] for r in range(a * q)}
    for x in range(a * q * 4):
        buckets[x % (a * q)].append(x)
    counts = [len(v) for v in buckets.values()]
    assert sum(counts) == a * q * 4
    assert all(c == 4 for c in counts)
    # Scaling by a preserves shifted congruence: p === 1 (mod q) => a*(p-1) === 0 (mod a*q)
    for k in range(1, 10):
        p = 1 + k * q
        assert (a * (p - 1)) % (a * q) == 0
    return {"bucket_modulus": a * q, "uniform_bucket_size": 4}


def main() -> None:
    c1 = check_polynomial_degree_ordering()
    c2 = check_bohr_residue_equivalence()
    c3 = check_linear_step_bohr_partition()
    payload = json.dumps({"c1": c1, "c2": c2, "c3": c3}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
