import hashlib
import json
from fractions import Fraction


def verify_markov_cov(x: Fraction, s_list: list[Fraction]) -> int:
    # Distribution over c -> (prob, sum(prob * pi_k))
    # Initialize k=1: C_1 = 0, Pi_1 = 1
    dist: dict[int, tuple[Fraction, Fraction]] = {0: (Fraction(1), Fraction(1))}
    prod_upper = Fraction(1)
    checks = 0
    for k, s_k in enumerate(s_list, start=1):
        # Verify E[Pi_k | C_k = c] is nonincreasing in c
        cond_vals = []
        for c in sorted(dist.keys()):
            pr, weighted = dist[c]
            assert pr > 0
            cond_vals.append(weighted / pr)
        for a, b in zip(cond_vals, cond_vals[1:]):
            assert a >= b, f"Monotonicity violated at step {k}: {cond_vals}"
        checks += 1

        # Verify eq:cov: E[x^{C_k} Pi_k] >= E[x^{C_k}] * E[Pi_k]
        e_xc = sum(pr * (x ** c) for c, (pr, _) in dist.items())
        e_pi = sum(weighted for _, (_, weighted) in dist.items())
        e_xc_pi = sum(weighted * (x ** c) for c, (_, weighted) in dist.items())
        assert e_xc_pi >= e_xc * e_pi, f"Covariance violated at k={k}"
        checks += 1

        # Advance to k+1
        new_dist: dict[int, list[Fraction]] = {}
        for c, (pr, weighted) in dist.items():
            xc = x ** c
            # J_k = 0: stays at c, Pi unchanged
            if c not in new_dist:
                new_dist[c] = [Fraction(0), Fraction(0)]
            new_dist[c][0] += pr * (1 - xc)
            new_dist[c][1] += weighted * (1 - xc)
            # J_k = 1: c -> c+1, Pi -> Pi * s_k
            if (c + 1) not in new_dist:
                new_dist[c + 1] = [Fraction(0), Fraction(0)]
            new_dist[c + 1][0] += pr * xc
            new_dist[c + 1][1] += weighted * xc * s_k

        dist = {c: (v[0], v[1]) for c, v in new_dist.items() if v[0] > 0}
        # Remark step 2: E[Pi_{k+1}] <= prod_{j <= k} (1 - (1 - s_j) * d_j)
        prod_upper *= (1 - (1 - s_k) * e_xc)
        e_pi_next = sum(weighted for _, (_, weighted) in dist.items())
        assert e_pi_next <= prod_upper, f"Step 2 bound violated at k={k}"
        checks += 1
    return checks


def verify_counting_id(x: Fraction, n: int) -> Fraction:
    # Distribution of C after n passes with survival probability x
    dist: dict[int, Fraction] = {0: Fraction(1)}
    for _ in range(n):
        nxt: dict[int, Fraction] = {}
        for c, pr in dist.items():
            xc = x ** c
            nxt[c] = nxt.get(c, Fraction(0)) + pr * (1 - xc)
            nxt[c + 1] = nxt.get(c + 1, Fraction(0)) + pr * xc
        dist = nxt
    e_inv = sum(pr / (x ** c) for c, pr in dist.items())
    expected = Fraction(1) + Fraction(n) * (1 - x) / x
    assert e_inv == expected, f"countingid mismatch: {e_inv} != {expected}"
    return e_inv


def main() -> None:
    checks = 0
    # 1. Lemma lem:cov & Remark rem:step2 across multiple survival probabilities and s profiles
    for x in [Fraction(1, 2), Fraction(2, 3), Fraction(3, 4), Fraction(4, 5)]:
        for s_list in [
            [Fraction(1, 2), Fraction(1, 3), Fraction(3, 4), Fraction(2, 5), Fraction(4, 5)],
            [Fraction(9, 10), Fraction(1, 10), Fraction(4, 5), Fraction(1, 2), Fraction(3, 5)],
            [Fraction(1, 4), Fraction(1, 4), Fraction(1, 4), Fraction(1, 4)],
        ]:
            checks += verify_markov_cov(x, s_list)

    # 2. Lemma lem:countingid E[x^{-C}] = 1 + n*(1-x)/x
    for x in [Fraction(1, 2), Fraction(2, 3), Fraction(3, 5), Fraction(4, 5)]:
        for n in range(1, 8):
            verify_counting_id(x, n)
            checks += 1

    # 3. Theorem thm:main tight instance at q = 0 (x = 1): sure 1 vs long shot (2 + 1/eps w.p. eps)
    for k_inv in [2, 3, 5, 10, 50]:
        eps = Fraction(1, k_inv)
        # Box 1: deterministic 1; Box 2: 2 + k_inv w.p. eps, else 0
        # W*(t) for 0 <= t <= 1: (1 - t) + eps * (2 + 1/eps - t) = 2 + eps - (1 + eps)*t
        # Solve t = W*(t) -> t* = (2 + eps) / (2 + eps) = 1? Wait:
        # Solve t = 2 + eps - (1 + eps)*t -> (2 + eps)*t = 2 + eps -> t* = 1!
        # Let's verify W*(t* = 1) = (1 - 1) + eps*(2 + 1/eps - 1) = 1 + eps?
        # Wait: if t* solves t = W*(t): let t* = (2 + eps) / (2 + eps) = 1 gives W*(1) = eps*(1 + 1/eps) = 1 + eps > 1!
        # Since t > 1, box 1 has w_1(t) = 0, so W*(t) = eps * (2 + 1/eps - t) = 1 + 2*eps - eps*t.
        # Solve t = 1 + 2*eps - eps*t -> t* = (1 + 2*eps)/(1 + eps) in (1, 2).
        t_star = (1 + 2 * eps) / (1 + eps)
        w_star = eps * (2 + Fraction(k_inv) - t_star)
        assert w_star == t_star
        # ALG(t*) only opens Box 2 (since r_1 = 1 < t*), expected value = eps*(2 + 1/eps) = 1 + 2*eps > t*
        alg_val = 1 + 2 * eps
        # OPT: open long shot first; if fails (1 - eps), collect sure 1 -> eps*(2+1/eps) + (1-eps)*1 = 2 + eps
        opt_val = 2 + eps
        assert alg_val >= t_star
        assert 2 * t_star >= opt_val  # since 2*(1+2eps)/(1+eps) - (2+eps) = eps*(1-eps)/(1+eps) >= 0!
        checks += 1

    cert_payload = {
        "arxiv_id": "2612.07197",
        "checks": checks,
        "counting_x2_3_n6": str(verify_counting_id(Fraction(2, 3), 6)),
    }
    sha = hashlib.sha256(json.dumps(cert_payload, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS: {checks}/{checks} PASSED")
    print(f"CERT_SHA256: {sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
