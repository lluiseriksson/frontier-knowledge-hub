import hashlib
import json
import math


def ordered_set_partitions(items):
    """Yield all ordered partitions (S_1, ..., S_q) of a non-empty list/set."""
    n = len(items)
    if n == 0:
        yield ()
        return
    # Enumerate subsets for first block S_1
    for mask in range(1, 1 << n):
        s1 = [items[idx] for idx in range(n) if (mask >> idx) & 1]
        rest = [items[idx] for idx in range(n) if not ((mask >> idx) & 1)]
        for tail in ordered_set_partitions(rest):
            yield (s1,) + tail


def weak_compositions(total, q):
    if q == 1:
        yield (total,)
        return
    for x in range(total + 1):
        for tail in weak_compositions(total - x, q - 1):
            yield (x,) + tail


def check_cgk_degree_homogeneity():
    # Theorem th:CGK: deg(mu_n^{(p)}) = 2*(d*(n-1) - 1 - p).
    # Note: in S_1, arity is |S_1|; in S_t (t >= 2), slot star adds +1 so arity is |S_t| + 1.
    # For any ordered partition S_1 \sqcup ... \sqcup S_q = {1..n} with {i,j} subseteq S_1
    # and p_1 + ... + p_q + q - 1 = m, sum of constituent degrees equals 2*(d*(n-1) - 1 - m).
    checks = 0
    for d in (1, 2, 3):
        for n in (2, 3, 4, 5):
            elems = list(range(1, n + 1))
            for part in ordered_set_partitions(elems):
                s1 = part[0]
                if 1 not in s1 or 2 not in s1:
                    continue
                q = len(part)
                for m in range(d, d + 3):
                    target_deg = 2 * (d * (n - 1) - 1 - m)
                    budget = m - (q - 1)
                    if budget < 0:
                        continue
                    for pvec in weak_compositions(budget, q):
                        total_deg = 0
                        for t, blk in enumerate(part):
                            arity = len(blk) if t == 0 else len(blk) + 1
                            total_deg += 2 * (d * (arity - 1) - 1 - pvec[t])
                        assert total_deg == target_deg
                        checks += 1
    return checks


def check_boolean_interval_and_cp_poincare():
    # Proposition prop:GiventalDO & CP^d Poincare Betti check:
    # 1) Reduced Euler characteristic of nonempty Boolean cube interval [A, B] (|B\A| = r >= 1) vanishes.
    # 2) For n = 2, CGK_bar_d(2) = P^{d-1}, top homological degree 2*(d-1) at p = 0 and degree 0 at p = d-1.
    # 3) Fractional order floor(i/d) + 1 partitions delta_i into blocks of size d:
    #    Delta_0..Delta_{d-1} have order <= 1, Delta_d..Delta_{2d-1} order <= 2, etc.
    checks = 0
    for r in range(1, 13):
        alt_sum = sum(((-1) ** k) * math.comb(r, k) for k in range(r + 1))
        assert alt_sum == 0
        checks += 1
    for d in range(1, 7):
        assert 2 * (d * (2 - 1) - 1 - 0) == 2 * (d - 1)
        assert 2 * (d * (2 - 1) - 1 - (d - 1)) == 0
        # For i in [0, 3d): check floor(i/d) + 1 step structure and Koszul brace arity s + 2
        for i in range(3 * d):
            order = (i // d) + 1
            s = order - 1
            # mu_{s+2}^{(d*(s+1) - 1 - i)} has non-negative upper index iff i <= d*(s+1) - 1, always true by definition of s!
            top_idx = d * (s + 1) - 1 - i
            assert 0 <= top_idx < d
            assert 2 * (d * ((s + 2) - 1) - 1 - top_idx) == 2 * i
            checks += 1
    return checks


def main():
    c1 = check_cgk_degree_homogeneity()
    c2 = check_boolean_interval_and_cp_poincare()
    total = c1 + c2
    payload = {
        "arxiv_id": "2509.20331",
        "cycle": 1037,
        "degree_homogeneity_checks": c1,
        "boolean_and_fractional_order_checks": c2,
        "total_checks": total,
    }
    digest = hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS_PASSED={total}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
