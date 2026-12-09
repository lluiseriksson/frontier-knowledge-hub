"""Exact pure-stdlib zero-float verifier for arXiv:2612.10101 (lightRF Exact CART ANOVA)."""
from fractions import Fraction
import hashlib
import json


def verify_cart_anova(y_vals: list[Fraction]) -> dict:
    """Verify exact ANOVA identity Delta_REG(k) = (k*(n-k)/n)*(Y_L - Y_R)^2 for ALL splits k."""
    n = len(y_vals)
    assert n >= 2
    y_bar = sum(y_vals, Fraction(0)) / n
    tss = sum(((y - y_bar) ** 2 for y in y_vals), Fraction(0))

    gains: list[Fraction] = []
    rss_list: list[Fraction] = []
    for k in range(1, n):
        left = y_vals[:k]
        right = y_vals[k:]
        mu_l = sum(left, Fraction(0)) / k
        mu_r = sum(right, Fraction(0)) / (n - k)
        rss_k = sum(((y - mu_l) ** 2 for y in left), Fraction(0)) + sum(((y - mu_r) ** 2 for y in right), Fraction(0))
        delta_rss = tss - rss_k
        anova_formula = Fraction(k * (n - k), n) * ((mu_l - mu_r) ** 2)
        assert delta_rss == anova_formula
        assert delta_rss >= 0
        # Normalized variance reduction G_n(tau) = tau*(1-tau)*(mu_l - mu_r)^2 == delta_rss / n
        tau = Fraction(k, n)
        g_norm = tau * (Fraction(1) - tau) * ((mu_l - mu_r) ** 2)
        assert g_norm == delta_rss / n
        gains.append(delta_rss)
        rss_list.append(rss_k)

    # Exact argmax Delta_REG == argmin RSS bijection
    best_gain_k = max(range(len(gains)), key=lambda i: gains[i])
    best_rss_k = min(range(len(rss_list)), key=lambda i: rss_list[i])
    assert best_gain_k == best_rss_k
    return {
        "n": n,
        "tss": str(tss),
        "best_k": best_gain_k + 1,
        "best_gain": str(gains[best_gain_k]),
        "anova_exact_all_k": True,
    }


def main() -> None:
    r1 = verify_cart_anova([Fraction(1), Fraction(2), Fraction(5), Fraction(6), Fraction(10)])
    r2 = verify_cart_anova([Fraction(3), Fraction(3), Fraction(3), Fraction(9), Fraction(9)])
    r3 = verify_cart_anova([Fraction(4), Fraction(4), Fraction(4), Fraction(4)])
    assert Fraction(r3["best_gain"]) == Fraction(0)  # constant labels => 0 information gain everywhere
    assert r2["best_k"] == 3 and Fraction(r2["best_gain"]) == Fraction(216, 5)  # 6/5 * 36 = 216/5!

    payload = json.dumps({"paper": "2612.10101", "r1": r1, "r2": r2, "r3": r3}, sort_keys=True)
    cert_sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
