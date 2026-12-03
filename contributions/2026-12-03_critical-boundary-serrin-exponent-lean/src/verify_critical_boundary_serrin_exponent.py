"""Exact-Q verifier for critical boundary Serrin exponent (N+1)/(N-1) & Poisson scaling (arXiv:2612.04052)."""
from fractions import Fraction
import hashlib

def main():
    lines = []
    ok = True

    # 1. Exact critical exponent hierarchy for N = 3..12:
    # 1 < p_bdy = (N+1)/(N-1) < p_int = N/(N-2) < p_sob = (N+2)/(N-2)
    # and exact gap p_int - p_bdy = 2 / ((N-1)*(N-2))
    for N in range(3, 13):
        p_bdy = Fraction(N + 1, N - 1)
        p_int = Fraction(N, N - 2)
        p_sob = Fraction(N + 2, N - 2)
        gap = p_int - p_bdy
        gap_exact = Fraction(2, (N - 1) * (N - 2))
        alpha_bdy = Fraction(2) / (p_bdy - 1)  # exact Poisson singularity power N - 1
        alpha_int = Fraction(2) / (p_int - 1)  # exact fundamental-solution power N - 2
        row_ok = (
            1 < p_bdy < p_int < p_sob and
            gap == gap_exact and
            alpha_bdy == Fraction(N - 1) and
            alpha_int == Fraction(N - 2)
        )
        ok &= row_ok
        if N <= 6:
            lines.append(f"N={N}: p_bdy={p_bdy} p_int={p_int} p_sob={p_sob} gap={gap} alpha_bdy={alpha_bdy}")

    # 2. Exact scaling check for critical inequality 0 <= -Delta u <= u^{(N+1)/(N-1)}:
    # If u(x) ~ r^{-alpha}, then -Delta u ~ r^{-alpha-2} and u^p ~ r^{-p*alpha}; balance alpha + 2 = p * alpha
    bal_ok = all((N - 1) + 2 == Fraction(N + 1, N - 1) * (N - 1) for N in range(3, 13))
    ok &= bal_ok
    lines.append(f"poisson_scaling_balance_N3_12={bal_ok}")

    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode()).hexdigest()[:16]
    print(payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL:", "ALL PASS" if ok else "FAIL")
    assert ok

if __name__ == "__main__":
    main()
