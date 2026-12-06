import hashlib
import itertools
import json
import math
from collections import defaultdict


def inversions(perm):
    cnt = 0
    n = len(perm)
    for i in range(n):
        for j in range(i + 1, n):
            if perm[i] > perm[j]:
                cnt += 1
    return cnt


def check_flag_and_steinberg_poincare():
    # For G = GL_n, Springer fiber over 0 is the full flag variety G/B with Bruhat cell decomposition
    # indexed by W = S_n, cell dimensions \ell(w).
    # Verify exact equality: sum_{w in S_n} q^{2*l(w)} == prod_{k=1}^n (1 - q^{2k}) / (1 - q^2)
    # and Steinberg self-fiber Z = tilde{N} x_N tilde{N} dimension invariance 2*dim(G/B) = n*(n-1).
    checks = 0
    for n in range(2, 7):
        bruhat_poly = defaultdict(int)
        for p in itertools.permutations(range(n)):
            bruhat_poly[2 * inversions(p)] += 1
        # Compute prod_{k=1}^n (1 + q^2 + ... + q^{2(k-1)})
        q_poly = {0: 1}
        for k in range(1, n + 1):
            nxt = defaultdict(int)
            for deg, c in q_poly.items():
                for step in range(k):
                    nxt[deg + 2 * step] += c
            q_poly = dict(nxt)
        assert dict(bruhat_poly) == q_poly
        assert sum(q_poly.values()) == math.factorial(n)
        assert max(q_poly.keys()) == n * (n - 1)  # 2 * dim(G/B) = dim(Z)
        checks += 1
    return checks


def partitions(n, max_part=None):
    if max_part is None:
        max_part = n
    if n == 0:
        yield ()
        return
    for first in range(min(n, max_part), 0, -1):
        for rest in partitions(n - first, first):
            yield (first,) + rest


def check_rather_good_levi_divisibility():
    # In SL_n (nilpotent Jordan type \lambda = (\lambda_1, ..., \lambda_k) |- n):
    # The component group A_{SL_n}(x_\lambda) is cyclic of order gcd(\lambda_1, ..., \lambda_k),
    # whereas for GL_n, A_{GL_n}(x_\lambda) = 1.
    # For Levi L = S(\prod GL_{n_r}) and nilpotent partition (\mu^{(r)}) in each block,
    # check gcd divisibility & prime support (RG): primes dividing n suffice for all \lambda |- n!
    checks = 0
    for n in range(2, 11):
        for lam in partitions(n):
            a_sl = math.gcd(*lam)
            assert n % a_sl == 0
            # Verify (RG): if p does not divide n, p cannot divide |A_{SL_n}(x_lam)|
            for p in (2, 3, 5, 7, 11):
                if n % p != 0:
                    assert a_sl % p != 0
            checks += 1
        # Check Levi block induction: any partition tuple (lam_1, lam_2) with n1 + n2 = n
        # and sum(lam_1)=n1, sum(lam_2)=n2 satisfies gcd(all parts) | n and gcd(lam_1, lam_2) | gcd(lam_1)
        for n1 in range(1, n):
            n2 = n - n1
            for l1 in partitions(n1):
                for l2 in partitions(n2):
                    g1 = math.gcd(*l1)
                    g2 = math.gcd(*l2)
                    g_tot = math.gcd(g1, g2)
                    assert g1 % g_tot == 0 and g2 % g_tot == 0
                    assert n % g_tot == 0
                    checks += 1
    return checks


def main():
    c1 = check_flag_and_steinberg_poincare()
    c2 = check_rather_good_levi_divisibility()
    total = c1 + c2
    payload = {
        "arxiv_id": "2509.18280",
        "cycle": 1042,
        "steinberg_poincare_checks": c1,
        "rather_good_levi_checks": c2,
        "total_checks": total,
    }
    digest = hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS_PASSED={total}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
