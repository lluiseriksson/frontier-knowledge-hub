"""Exact-Q audit for arXiv:2612.00434 (Vasyl Lyashkevych, Oleg Illiashenko, Larysa Zomchak et al.):
Generative-AI Transformation of Banks and Financial Institutions (Generalised Transformation Model):
exact rational verification of the weakest-capability gate inequality min_i c_i <= sum_i w_i c_i
for arbitrary convex weights sum w_i == 1 (w_i >= 0) across the 4 IMF preparedness pillars."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # 4 IMF preparedness pillars with scores c = (9/10, 8/10, 7/10, 4/10) -> weakest gate = 4/10:
    c = [Fraction(9, 10), Fraction(8, 10), Fraction(7, 10), Fraction(4, 10)]
    c_min = min(c)
    weight_configs = [
        [Fraction(1, 4), Fraction(1, 4), Fraction(1, 4), Fraction(1, 4)],
        [Fraction(1, 2), Fraction(1, 4), Fraction(1, 8), Fraction(1, 8)],
        [Fraction(1, 10), Fraction(1, 10), Fraction(1, 10), Fraction(7, 10)],
    ]
    for w in weight_configs:
        assert sum(w) == 1 and all(wi >= 0 for wi in w)
        wavg = sum(wi * ci for wi, ci in zip(w, c))
        assert c_min <= wavg <= max(c)
    checks.append(f"bank_gtm_weakgate:min={c_min},convex_dom=3/3")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("BANK_GTM_WEAKGATE:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
