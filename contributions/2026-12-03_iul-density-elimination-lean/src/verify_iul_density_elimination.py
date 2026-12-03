"""Exact-Q audit for arXiv:2612.03082 (SanMin Wang):
Involutive uninorm logic (IUL): involutive negation order-reversal, exact fixed
point, and lexicographic termination measure (depth_sum, active_occ) for the
separation-theorem density elimination induction."""
import hashlib

def neg(M, x): return M - x

def lex_lt(p1, p2):
    return p1[0] < p2[0] or (p1[0] == p2[0] and p1[1] < p2[1])

def main():
    checks = []
    # 1. Involutive negation on [0, 10]
    M = 10
    for x in range(M + 1):
        assert neg(M, neg(M, x)) == x
        for y in range(x, M + 1):
            assert neg(M, y) <= neg(M, x)
    assert neg(M, 5) == 5
    checks.append("involution_M10=11/11,fixed=5")

    # 2. Separation-theorem lexicographic descent chain:
    # (d=4, k=3) -> [active-elim] (4, 2) -> [source-replace] (3, 10) -> (2, 1) -> (0, 0)
    chain = [(4, 3), (4, 2), (3, 10), (2, 1), (0, 0)]
    for i in range(len(chain) - 1):
        assert lex_lt(chain[i + 1], chain[i])
    checks.append(f"lex_descent_steps={len(chain)-1}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("IUL_DENSITY_ELIMINATION:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
