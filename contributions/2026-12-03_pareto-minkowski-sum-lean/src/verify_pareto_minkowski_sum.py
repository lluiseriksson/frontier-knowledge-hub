"""Exact-Q verifier for Pareto-sum pruning Pareto(A+B) = Pareto(Pareto(A)+Pareto(B)) (arXiv:2612.04317)."""
from fractions import Fraction
import hashlib

def dominates(p, q):
    return p[0] <= q[0] and p[1] <= q[1] and (p[0] < q[0] or p[1] < q[1])

def pareto_front(pts):
    uniq = sorted(set(pts))
    return [p for p in uniq if not any(dominates(q, p) for q in uniq)]

def minkowski_sum(A, B):
    return [(a[0] + b[0], a[1] + b[1]) for a in A for b in B]

def main():
    lines = []
    ok = True

    # 1. Exact Pareto-sum reduction identity Pareto(A + B) == Pareto(Pareto(A) + Pareto(B))
    A = [(Fraction(1), Fraction(5)), (Fraction(2), Fraction(3)), (Fraction(4), Fraction(1)),
         (Fraction(3), Fraction(4)), (Fraction(5), Fraction(2))]  # last 2 dominated!
    B = [(Fraction(0), Fraction(4)), (Fraction(2), Fraction(1)), (Fraction(1), Fraction(5)),
         (Fraction(3), Fraction(3))]  # last 2 dominated!
    pA, pB = pareto_front(A), pareto_front(B)
    full_sum_pf = pareto_front(minkowski_sum(A, B))
    pruned_sum_pf = pareto_front(minkowski_sum(pA, pB))
    eq_ok = (full_sum_pf == pruned_sum_pf and len(pA) == 3 and len(pB) == 2 and len(full_sum_pf) == 5)
    ok &= eq_ok
    lines.append(f"pareto_sum_reduction: |A|={len(A)}->|P(A)|={len(pA)} |B|={len(B)}->|P(B)|={len(pB)} |P(A+B)|={len(full_sum_pf)} exact={eq_ok}")

    # 2. Antichain property: no pair in Pareto(A+B) dominates another; strictly decreasing y when sorted by x
    anti_ok = all(not dominates(full_sum_pf[i], full_sum_pf[j]) for i in range(len(full_sum_pf)) for j in range(len(full_sum_pf)))
    mono_ok = all(full_sum_pf[i][0] < full_sum_pf[i + 1][0] and full_sum_pf[i][1] > full_sum_pf[i + 1][1]
                  for i in range(len(full_sum_pf) - 1))
    ok &= (anti_ok and mono_ok)
    lines.append(f"pareto_front_antichain={anti_ok} strictly_tradeoff_ordered={mono_ok}")

    # 3. Output-sensitive size bound |Pareto(A+B)| <= |Pareto(A)| * |Pareto(B)|
    bound_ok = (len(full_sum_pf) <= len(pA) * len(pB))
    ok &= bound_ok
    lines.append(f"output_sensitive_bound: {len(full_sum_pf)} <= {len(pA)*len(pB)} ok={bound_ok}")

    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode()).hexdigest()[:16]
    print(payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL:", "ALL PASS" if ok else "FAIL")
    assert ok

if __name__ == "__main__":
    main()
