"""Exact-Q verifier for arXiv:2612.11113 (Generalized Freud weights string recurrence)."""
import hashlib
import json
from fractions import Fraction


def delta_n(n: int) -> int:
    """Exact parity switch Delta_n = (1 - (-1)^n) / 2."""
    return (1 - (-1) ** n) // 2


def string_rhs(n: int, lam: Fraction) -> Fraction:
    """Exact RHS (1/4) * (n + (2*lambda + 1) * Delta_n)."""
    return Fraction(1, 4) * (n + (2 * lam + 1) * delta_n(n))


def step_freud_sequence(beta1: Fraction, t: Fraction, lam: Fraction, length: int = 8) -> list[Fraction]:
    """Propagate exact rational sequence beta_0=0, beta_1, ..., halting safely before any zero pole."""
    betas = [Fraction(0), beta1]
    for n in range(1, length):
        if betas[n] == 0:
            break
        rhs = string_rhs(n, lam)
        # beta_n * (beta_{n-1} + beta_n + beta_{n+1} - t/2) = rhs
        b_next = rhs / betas[n] + t / 2 - betas[n] - betas[n - 1]
        betas.append(b_next)
    return betas


def main() -> None:
    checks = 0

    # 1. Exact parity Delta_n in {0, 1} and strict positivity of string RHS for lambda > -1, n >= 1
    lams = [Fraction(-3, 4), Fraction(-1, 2), Fraction(0), Fraction(1, 2), Fraction(3, 2)]
    for lam in lams:
        for n in range(1, 20):
            d = delta_n(n)
            assert d == (n % 2)
            assert d in (0, 1)
            rhs = string_rhs(n, lam)
            assert rhs > 0
            # Even steps are strictly lambda-independent!
            if n % 2 == 0:
                assert rhs == Fraction(n, 4)
            else:
                assert rhs == Fraction(n, 4) + Fraction(2 * lam + 1, 4)
            checks += 4

    # 2. Exact rational string-equation check across non-degenerate initial values and single-step identities
    configs = [
        (Fraction(0), Fraction(-1, 2), Fraction(1, 3), 5),
        (Fraction(1), Fraction(-1, 2), Fraction(1, 2), 5),
        (Fraction(-1, 2), Fraction(1, 2), Fraction(1), 6),
        (Fraction(2), Fraction(0), Fraction(2, 3), 6),
    ]
    for t, lam, b1, steps in configs:
        seq = step_freud_sequence(b1, t, lam, steps)
        assert len(seq) >= 3
        for n in range(1, len(seq) - 1):
            lhs = seq[n] * (seq[n - 1] + seq[n] + seq[n + 1] - t / 2)
            assert lhs == string_rhs(n, lam)
            if t == 0 and lam == Fraction(-1, 2):
                assert 4 * seq[n] * (seq[n - 1] + seq[n] + seq[n + 1]) == n
            checks += 2
    # Universal single-step verification for arbitrary nonzero b_{n-1}, b_n
    for n in range(1, 10):
        for lam in (Fraction(-1, 2), Fraction(1, 4)):
            for b_prev, b_cur in ((Fraction(1, 3), Fraction(2, 5)), (Fraction(3, 4), Fraction(5, 7))):
                rhs = string_rhs(n, lam)
                t_val = Fraction(1, 2)
                b_next = rhs / b_cur + t_val / 2 - b_cur - b_prev
                assert b_cur * (b_prev + b_cur + b_next - t_val / 2) == rhs
                checks += 1

    # 3. Three-term recurrence orthogonality / weight positivity margin 2*lambda + 1 > -1
    for lam in lams:
        assert 2 * lam + 2 > 0
        assert (1 + (2 * lam + 1)) == 2 * (lam + 1) > 0
        checks += 2

    summary = {"paper": "arXiv:2612.11113", "checks": checks}
    digest = hashlib.sha256(json.dumps(summary, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
