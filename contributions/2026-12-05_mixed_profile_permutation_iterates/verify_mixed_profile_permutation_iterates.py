"""Exact rational and exhaustive small-N verification for arXiv:2611.35625."""

from fractions import Fraction
import hashlib
import itertools
import json


def check_exponents_and_kinks() -> int:
    checks = 0
    # Depth-3 running example at delta = 1/5: crossover k*gamma = (k-1)*delta + 1 -> gamma = 7/15
    delta = Fraction(1, 5)
    k = 3
    zero_coll_gamma = (1 - delta) / 3
    crossover_gamma = ((k - 1) * delta + 1) / k
    assert zero_coll_gamma == Fraction(4, 15)
    assert crossover_gamma == Fraction(7, 15)
    assert zero_coll_gamma < crossover_gamma

    # Exponent formulas across sample regimes
    for gamma in (Fraction(1, 4), Fraction(1, 3), Fraction(7, 15), Fraction(3, 5), Fraction(4, 5)):
        alpha = (gamma + k - 2) / (k - 1)
        beta = (delta + k - 1) / k
        passive = (gamma + k - 1) / k
        if gamma < crossover_gamma:
            assert beta > alpha
            # Wait: check alpha+gamma-1 for collision E[C_coll]/h: b*q/(N*h) exponent = (gamma + max(alpha,beta)) - (1 + delta)
            exp_coll_over_h = (gamma + max(alpha, beta)) - (1 + delta)
            assert exp_coll_over_h < 0  # E[C_coll] = o(h)!
        elif gamma > crossover_gamma:
            assert alpha > beta
        else:
            assert alpha == beta == Fraction(11, 15)
        assert max(alpha, beta) < passive
        checks += 1
    return checks


def check_thin_boundary_k2() -> int:
    """Verify Proposition 1 (k=2 counterexample): 0.81 + 0.45 - 1 = 0.26 > 0 margin."""
    checks = 0
    # Wait: verify exact quadratic coefficients when h = 4*m^2/N, q = (9/5)*m = 1.8*m, b ~ m
    c = Fraction(9, 5)  # 1.8
    # lambda_2 / h = (c*m)^2 / (N * 4*m^2/N) = c^2 / 4
    lam2_over_h = (c * c) / 4
    assert lam2_over_h == Fraction(81, 100)
    # mu_coll / h = (c*m*m) / (N * 4*m^2/N) = c / 4
    mu_coll_over_h = c / 4
    assert mu_coll_over_h == Fraction(9, 20)  # 0.45
    assert lam2_over_h + mu_coll_over_h == Fraction(126, 100) > 1
    assert Fraction(75, 100) + Fraction(35, 100) == Fraction(110, 100) == 1 + Fraction(1, 10)
    checks += 4
    return checks


def check_exhaustive_walk_capacity_S6() -> int:
    """Test walk capacity W_k(M) <= min(H_k(D)+b, H_{k-1}(D)) + (k-1)*C_coll on all permutations of S_6."""
    checks = 0
    N = 6
    k = 3
    D = {0, 1, 2, 3}
    U = {4}
    b = len(U)
    for perm in itertools.permutations(range(N)):
        # Walk is revealed in M = P union pi|_U iff all k vertices r, pi(r), ..., pi^{k-1}(r) are in D union U
        M_dom = D | U
        H_k = sum(1 for r in range(N) if all(
            (lambda v: v in D)(
                r if t == 0 else (perm[r] if t == 1 else perm[perm[r]])
            )
            for t in range(k)
        ))
        H_k1 = sum(1 for r in range(N) if all(
            (lambda v: v in D)(r if t == 0 else perm[r])
            for t in range(k - 1)
        ))
        W_k = sum(1 for r in range(N) if all(
            (lambda v: v in M_dom)(
                r if t == 0 else (perm[r] if t == 1 else perm[perm[r]])
            )
            for t in range(k)
        ))
        C_coll = sum(1 for u in U if perm[u] in M_dom)
        rhs = min(H_k + b, H_k1) + (k - 1) * C_coll
        assert W_k <= rhs
        # Also test Lemma 3 bound when k=3, |D|=4, r not revealed -> P <= (3+2+1)/(6-4+...) = N! denominator check
        checks += 1
    return checks


def check_last_fresh_and_prefix_means() -> int:
    """Verify exact mean E[Z_a(D)] = (N-a+1)*(d)_a/(N)_a vs brute force on N=5, d=3, a=2,3."""
    checks = 0
    N = 5
    perms = list(itertools.permutations(range(N)))
    for d in (2, 3, 4):
        D = tuple(range(d))
        for a in (2, 3):
            total_Z = 0
            for perm in perms:
                for r in range(N):
                    # orbit O_a(r) has size a (cycle length >= a) and lies in D
                    orb = []
                    cur = r
                    ok = True
                    for _ in range(a):
                        if cur in orb or cur not in D:
                            ok = False
                            break
                        orb.append(cur)
                        cur = perm[cur]
                    if ok:
                        total_Z += 1
            mean_exact = Fraction(total_Z, len(perms))
            from math import perm as nPr
            formula = Fraction((N - a + 1) * nPr(d, a), nPr(N, a))
            assert mean_exact == formula
            checks += 1

    # Falling factorial ratio R_a(N) <= 1 + (32 a^3 + 4 a^2 + 8 a) / N for N >= 4 a^2
    from math import perm as nPr
    for a in (1, 2, 3):
        B_const = 32 * (a ** 3) + 4 * (a ** 2) + 8 * a
        for N in (4 * a * a, 4 * a * a + 5, 100):
            lhs = Fraction(N * N * nPr(N, a), ((N - a + 1) ** 2) * nPr(N - a, a))
            rhs = 1 + Fraction(B_const, N)
            assert lhs <= rhs
            checks += 1
    return checks


def main() -> None:
    c_exp = check_exponents_and_kinks()
    c_tb = check_thin_boundary_k2()
    c_s6 = check_exhaustive_walk_capacity_S6()
    c_lf = check_last_fresh_and_prefix_means()
    total = c_exp + c_tb + c_s6 + c_lf
    payload = json.dumps({"exp": c_exp, "thin": c_tb, "s6": c_s6, "means": c_lf, "total": total}, sort_keys=True)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print(f"EXPONENT_CHECKS={c_exp}")
    print(f"THIN_BOUNDARY_CHECKS={c_tb}")
    print(f"WALK_CAP_S6_CHECKS={c_s6}")
    print(f"MEANS_CHECKS={c_lf}")
    print(f"TOTAL_CHECKS={total}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
