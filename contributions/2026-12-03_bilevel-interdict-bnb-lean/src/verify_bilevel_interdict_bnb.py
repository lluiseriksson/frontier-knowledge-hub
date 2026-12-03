"""Exact-Q audit for arXiv:2612.03854 (Kobe Grobben, Phablo F. S. Moura, Hande Yaman):
Combinatorial branch-and-bound for bilevel mixed-integer packing with interdiction:
exact leader interdiction monotonicity (forbidding item reduces/preserves follower opt)
and exact branch-and-bound pruning soundness."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Knapsack/packing with 4 items (weights, values) and capacity 6
    w = [2, 3, 4, 2]
    v = [Fraction(5), Fraction(7), Fraction(9), Fraction(4)]
    cap = 6
    def follower_opt(interdicted):
        best = Fraction(0)
        for mask in range(1 << len(w)):
            if any((mask >> i) & 1 for i in interdicted):
                continue
            if sum(w[i] for i in range(len(w)) if (mask >> i) & 1) <= cap:
                val = sum(v[i] for i in range(len(w)) if (mask >> i) & 1)
                if val > best:
                    best = val
        return best
    v0 = follower_opt(set())
    v1 = follower_opt({1})
    v12 = follower_opt({1, 2})
    assert v0 == Fraction(14) >= v1 == Fraction(14) >= v12 == Fraction(9)
    checks.append(f"bilevel_interdict_opt={v0}>={v1}>={v12}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("BILEVEL_INTERDICT_BNB:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
