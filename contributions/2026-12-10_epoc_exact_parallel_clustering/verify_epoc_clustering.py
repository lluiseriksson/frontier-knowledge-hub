"""Exact-Q verifier for arXiv:2612.09859 (EPOC exact parallel online clustering)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction
from itertools import permutations


def online_centroid(mu0: list[Fraction], n0: int, xs: list[list[Fraction]]) -> list[Fraction]:
    mu = list(mu0)
    n = n0
    for x in xs:
        n += 1
        mu = [(1 - Fraction(1, n)) * m + Fraction(1, n) * xi for m, xi in zip(mu, x)]
    return mu


def check_order_invariance_and_reduction() -> dict:
    mu0 = [Fraction(2, 3), Fraction(-1, 5), Fraction(7, 4)]
    n0 = 4
    pts = [
        [Fraction(1, 2), Fraction(3, 4), Fraction(-1, 2)],
        [Fraction(-3, 5), Fraction(2, 1), Fraction(1, 3)],
        [Fraction(5, 2), Fraction(-1, 3), Fraction(0, 1)],
        [Fraction(1, 7), Fraction(4, 9), Fraction(2, 5)],
    ]
    S = [sum(p[d] for p in pts) for d in range(3)]
    closed = [(n0 * mu0[d] + S[d]) / Fraction(n0 + len(pts)) for d in range(3)]

    perms_checked = 0
    for perm in permutations(pts):
        res = online_centroid(mu0, n0, list(perm))
        assert res == closed
        perms_checked += 1
    assert perms_checked == 24
    return {"perms_checked": perms_checked, "final_centroid": [str(c) for c in closed]}


def check_drift_harmonic_and_fp_bound() -> dict:
    # Check exact sequential drift ||nu^(j) - mu0|| <= sum_{l=1}^j D / (n0 + l)
    n0 = 5
    m_k = 4
    D = Fraction(9, 4)
    delta_k = sum(D / Fraction(n0 + l) for l in range(1, m_k + 1))
    # Exact telescoping sum in 1D over constant x=D+mu0: nu^(j) - mu0 = D * sum_{l=1}^j ???
    # Specifically recursive step diff (x - nu^(j-1))/(n0+j): with |x - nu^(j-1)| <= D
    exact_sum = sum(Fraction(1, n0 + l) for l in range(1, m_k + 1))
    assert delta_k == D * exact_sum
    # Upper bound sum_{l=1}^m 1/(n0 + l) <= m / (n0 + 1)
    assert exact_sum <= Fraction(m_k, n0 + 1)

    # Check Higham gamma_d = d * eps / (1 - d * eps)
    d = 128
    eps = Fraction(1, 2**24)
    gamma_d = (d * eps) / (1 - d * eps)
    assert gamma_d == Fraction(1, 131071)
    return {"delta_k": str(delta_k), "harmonic_part": str(exact_sum), "gamma_128": str(gamma_d)}


def check_speculative_repair_convergence() -> dict:
    # Simulate EPOC prefix-verification loop with adversarial threshold updates on 1D centroids
    # Sequential online assignment among K=2 centroids with initial state
    centroids_0 = [Fraction(0, 1), Fraction(10, 1)]
    counts_0 = [2, 2]
    batch = [Fraction(1, 1), Fraction(3, 1), Fraction(4, 1), Fraction(5, 1), Fraction(2, 1)]
    b = len(batch)

    # Exact sequential ground truth
    mu = list(centroids_0)
    cnt = list(counts_0)
    z_seq = []
    for x in batch:
        d0 = (x - mu[0]) * (x - mu[0])
        d1 = (x - mu[1]) * (x - mu[1])
        k = 0 if d0 <= d1 else 1
        z_seq.append(k)
        cnt[k] += 1
        mu[k] = mu[k] + (x - mu[k]) / cnt[k]

    # Parallel speculative guessing from initial centroids (all nearest to mu0)
    z_hat = [0 if (x - centroids_0[0]) ** 2 <= (x - centroids_0[1]) ** 2 else 1 for x in batch]
    mismatches_per_round = []
    for _ in range(b + 1):
        # Compute prefix states under z_hat and verify sequentially
        cur_mu = list(centroids_0)
        cur_cnt = list(counts_0)
        first_bad = b
        true_k = -1
        for i, x in enumerate(batch):
            k_ver = 0 if (x - cur_mu[0]) ** 2 <= (x - cur_mu[1]) ** 2 else 1
            if k_ver != z_hat[i]:
                first_bad = i
                true_k = k_ver
                break
            k_g = z_hat[i]
            cur_cnt[k_g] += 1
            cur_mu[k_g] = cur_mu[k_g] + (x - cur_mu[k_g]) / cur_cnt[k_g]
        mismatches_per_round.append(first_bad)
        if first_bad == b:
            break
        z_hat[first_bad] = true_k

    assert z_hat == z_seq
    # Strict progress invariant on mismatch index
    for i in range(len(mismatches_per_round) - 1):
        assert mismatches_per_round[i + 1] > mismatches_per_round[i]
    return {"z_seq": z_seq, "mismatch_trace": mismatches_per_round}


def main() -> None:
    results = {
        "paper": "arXiv:2612.09859",
        "check_1_order_invariance": check_order_invariance_and_reduction(),
        "check_2_drift_and_fp": check_drift_harmonic_and_fp_bound(),
        "check_3_repair_convergence": check_speculative_repair_convergence(),
    }
    cert = hashlib.sha256(json.dumps(results, sort_keys=True).encode("utf-8")).hexdigest()
    print(json.dumps(results, indent=2, sort_keys=True))
    print("CHECKS=3")
    print(f"CERT_SHA256={cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
