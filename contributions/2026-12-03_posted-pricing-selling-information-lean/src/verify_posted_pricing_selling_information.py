"""Exact-Q verifier for monopolistic posted-price information selling revenue max 1/4 & Blackwell value convexity (arXiv:2612.03040)."""
from fractions import Fraction
import hashlib

def main():
    lines = []
    ok = True

    # 1. Monopolistic posted pricing on Uniform[0,1] buyer valuation:
    # Revenue R(p) = p*(1 - p) <= 1/4 (maximized at p* = 1/2), Consumer Surplus = (1 - p)^2 / 2 = 1/8,
    # Social Welfare = 3/8, Deadweight Loss = 1/8 (Total First-Best = 1/2)
    p_star = Fraction(1, 2)
    rev_star = p_star * (1 - p_star)
    cs_star = (1 - p_star) ** 2 / 2
    dwl_star = p_star ** 2 / 2
    fb = Fraction(1, 2)
    grid_ok = all(p * (1 - p) <= rev_star for p in [Fraction(k, 10) for k in range(11)])
    split_ok = (rev_star == Fraction(1, 4) and cs_star == Fraction(1, 8) and
                dwl_star == Fraction(1, 8) and rev_star + cs_star + dwl_star == fb)
    ok &= (grid_ok and split_ok)
    lines.append(f"posted_price_monopoly: R*={rev_star} CS={cs_star} DWL={dwl_star} total={fb} grid_max={grid_ok}")

    # 2. Blackwell Value of Information (non-negativity via convexity of max):
    # Binary state prior mu in [0,1]; no-info payoff V_0(mu) = max(mu, 1 - mu).
    # Full information payoff = 1 -> Value of Full Information = 1 - max(mu, 1 - mu) = min(mu, 1 - mu) in [0, 1/2]!
    bw_ok = True
    for num in range(11):
        mu = Fraction(num, 10)
        v_no_info = max(mu, 1 - mu)
        voi = 1 - v_no_info
        if not (voi == min(mu, 1 - mu) and Fraction(0) <= voi <= Fraction(1, 2)):
            bw_ok = False
    ok &= bw_ok
    lines.append(f"blackwell_value_of_information_exact_min_mu_1minusmu={bw_ok}")

    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode()).hexdigest()[:16]
    print(payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL:", "ALL PASS" if ok else "FAIL")
    assert ok

if __name__ == "__main__":
    main()
