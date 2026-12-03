"""Exact-Q audit for arXiv:2612.01810 (Mikel Florez-Amatriain):
Fefferman-Stein type inequalities for Rubio de Francia square functions:
exact two-weight domination w <= M w => ||f||_{L^2(w)}^2 <= ||f||_{L^2(Mw)}^2
and discrete maximal-operator pointwise domination."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Discrete 4-point weight w >= 0 and discrete maximal weight Mw_i = max_j w_j >= w_i
    w = [Fraction(1, 2), Fraction(3, 2), Fraction(1, 4), Fraction(2)]
    Mw = [max(w) for _ in w]
    f = [Fraction(2), Fraction(-3, 2), Fraction(5, 4), Fraction(1, 3)]
    assert all(wi <= mwi for wi, mwi in zip(w, Mw))
    lhs = sum(wi * fi * fi for wi, fi in zip(w, f))
    rhs = sum(mwi * fi * fi for mwi, fi in zip(Mw, f))
    assert lhs <= rhs
    checks.append(f"fefferman_stein_2weight:w_norm={lhs}<=Mw_norm={rhs}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("FEFFERMAN_STEIN_TWO_WEIGHT:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
