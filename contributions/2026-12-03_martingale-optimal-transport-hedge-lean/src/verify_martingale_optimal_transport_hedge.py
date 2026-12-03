"""Exact-Q verifier for Martingale Optimal Transport Strassen convex order & Put-Call parity static hedge (arXiv:2612.02887)."""
from fractions import Fraction
import hashlib

def main():
    lines = []
    ok = True

    # 1. Martingale Pythagorean variance expansion (Strassen convex order):
    # For any martingale transition X -> Y with E[Y | X] = X, E[Y^2] - E[X^2] = E[(Y - X)^2] >= 0!
    # Check 3-branch asymmetric martingale: X = 10 -> {7 (prob 1/2), 11 (prob 1/4), 15 (prob 1/4)}
    X = Fraction(10)
    branches = [(Fraction(7), Fraction(1, 2)), (Fraction(11), Fraction(1, 4)), (Fraction(15), Fraction(1, 4))]
    ey = sum(y * p for y, p in branches)
    ey2 = sum(y * y * p for y, p in branches)
    ediff2 = sum(((y - X) ** 2) * p for y, p in branches)
    mart_ok = (ey == X and ey2 - X * X == ediff2 and ediff2 == Fraction(11) and ey2 > X * X)
    ok &= mart_ok
    lines.append(f"mot_strassen_pythagorean: E[Y]={ey} E[Y^2]-X^2={ey2-X*X} E[(Y-X)^2]={ediff2} ok={mart_ok}")

    # 2. Model-free Put-Call Parity identity C(K) - P(K) == E[S] - K across strikes K = 6..16
    pcp_ok = True
    for K in [Fraction(6), Fraction(8), Fraction(10), Fraction(12), Fraction(16)]:
        call = sum(max(y - K, Fraction(0)) * p for y, p in branches)
        put = sum(max(K - y, Fraction(0)) * p for y, p in branches)
        if call - put != X - K:
            pcp_ok = False
    ok &= pcp_ok
    lines.append(f"model_free_put_call_parity_5strikes={pcp_ok}")

    # 3. Call-spread convexity (no butterfly arbitrage): C(K1) - 2*C((K1+K2)/2) + C(K2) >= 0
    c8 = sum(max(y - 8, Fraction(0)) * p for y, p in branches)
    c11 = sum(max(y - 11, Fraction(0)) * p for y, p in branches)
    c14 = sum(max(y - 14, Fraction(0)) * p for y, p in branches)
    bfly = c8 - 2 * c11 + c14
    bfly_ok = (bfly == Fraction(3, 4) >= 0)
    ok &= bfly_ok
    lines.append(f"butterfly_convexity_no_arb: C(8)-2C(11)+C(14)={bfly} >= 0 ok={bfly_ok}")

    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode()).hexdigest()[:16]
    print(payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL:", "ALL PASS" if ok else "FAIL")
    assert ok

if __name__ == "__main__":
    main()
