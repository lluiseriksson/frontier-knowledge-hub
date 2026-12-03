"""Exact-Q audit for arXiv:2612.03987 (Jonathan B. Hill):
High-dimensional Rademacher-multiplier wild bootstrap exact second-moment
preservation & heavy-tailed max-statistic L_inf <= L_1 / L_2 domination."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Exact Rademacher wild bootstrap average over all 2^3 = 8 sign patterns
    xs = [Fraction(7, 2), Fraction(-11, 3), Fraction(5, 4)]
    signs = [-1, 1]
    sq_sum = Fraction(0)
    mean_sum = Fraction(0)
    count = 0
    for s0 in signs:
        for s1 in signs:
            for s2 in signs:
                val = s0 * xs[0] + s1 * xs[1] + s2 * xs[2]
                mean_sum += val
                sq_sum += val ** 2
                count += 1
    assert count == 8
    assert mean_sum == 0
    expected_var = sum(x**2 for x in xs)
    assert sq_sum / count == expected_var
    checks.append(f"wild_boot_mean=0,var={expected_var}")

    # Heavy-tail max-statistic domination: max_i |S_i| <= sum_i |S_i| and max^2 <= sum S_i^2
    m = max(abs(x) for x in xs)
    l1 = sum(abs(x) for x in xs)
    l2sq = sum(x**2 for x in xs)
    assert m == Fraction(11, 3) <= l1 and m**2 <= l2sq
    checks.append(f"max={m},l1={l1},l2sq={l2sq}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("RADEMACHER_HEAVY_TAIL_BOOTSTRAP:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
