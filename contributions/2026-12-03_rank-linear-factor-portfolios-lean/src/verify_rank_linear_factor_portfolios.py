"""Exact-Q verifier for dollar-neutral rank-linear factor portfolios: zero sum & exact L^2 norm N(N^2-1)/3 (arXiv:2612.04009)."""
from fractions import Fraction
import hashlib

def main():
    lines = []
    ok = True

    # 1. Rank-linear factor weights w_i = 2*i - (N + 1) for i = 1..N (N = 2..15):
    # Exact dollar-neutrality sum(w_i) == 0, exact L^2 norm sum(w_i^2) == N*(N^2 - 1) / 3,
    # and exact Spearman-rank covariance sum(i * w_i) == N*(N^2 - 1) / 6!
    rank_ok = True
    for N in range(2, 16):
        w = [2 * i - (N + 1) for i in range(1, N + 1)]
        s1 = sum(w)
        s2 = sum(x * x for x in w)
        cov = sum(i * w[i - 1] for i in range(1, N + 1))
        if not (s1 == 0 and 3 * s2 == N * (N * N - 1) and 6 * cov == N * (N * N - 1)):
            rank_ok = False
    ok &= rank_ok
    lines.append(f"rank_linear_factor_portfolios_N2_to_15: dollar_neutral_L2_and_cov_exact={rank_ok}")

    # 2. Normalized unit-leverage rank-linear portfolio (sum |w_i| = 2 -> 1 long, 1 short):
    # For even N = 2m: sum_{i=1}^N |2i - (N+1)| = 2 * sum_{k=1}^m (2k - 1) = 2 * m^2 = N^2 / 2!
    lev_ok = all(sum(abs(2 * i - (2 * m + 1)) for i in range(1, 2 * m + 1)) == 2 * m * m
                 for m in range(1, 10))
    ok &= lev_ok
    lines.append(f"even_N_rank_linear_L1_leverage_exact_2m2={lev_ok}")

    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode()).hexdigest()[:16]
    print(payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL:", "ALL PASS" if ok else "FAIL")
    assert ok

if __name__ == "__main__":
    main()
