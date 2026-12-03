"""Exact-Q verifier for Gini coefficient bounds [0, (n-1)/n], scale invariance & Pigou-Dalton transfer monotonicity (arXiv:2612.03973)."""
from fractions import Fraction
import hashlib

def gini(xs):
    n = len(xs)
    s = sum(xs)
    num = sum(abs(xs[i] - xs[j]) for i in range(n) for j in range(i + 1, n))
    return num / (n * s)

def main():
    lines = []
    ok = True

    # 1. Exact 3-agent Gini bounds 0 <= G <= 2/3, equality=0, monopoly=2/3
    g_eq = gini([Fraction(10), Fraction(10), Fraction(10)])
    g_mid = gini([Fraction(1), Fraction(2), Fraction(3)])
    g_mon = gini([Fraction(0), Fraction(0), Fraction(10)])
    b_ok = (g_eq == 0 and g_mid == Fraction(2, 9) and g_mon == Fraction(2, 3))
    ok &= b_ok
    lines.append(f"gini_3agent: eq={g_eq} balanced={g_mid} monopoly={g_mon} ok={b_ok}")

    # 2. Exact scale invariance G(c*x) == G(x) and Pigou-Dalton progressive transfer reduction
    x = [Fraction(1), Fraction(4), Fraction(10)]
    x_scaled = [Fraction(7, 3) * v for v in x]
    x_transfer = [Fraction(2), Fraction(4), Fraction(9)]  # transfer 1 from richest to poorest
    inv_ok = (gini(x_scaled) == gini(x) and gini(x_transfer) < gini(x))
    ok &= inv_ok
    lines.append(f"gini_properties: G(x)={gini(x)} G(c*x)={gini(x_scaled)} G(transfer)={gini(x_transfer)} ok={inv_ok}")

    # 3. General n-agent upper bound G <= (n-1)/n attained at monopoly (0,..,0,1) for n=2..8
    n_ok = all(gini([Fraction(0)] * (n - 1) + [Fraction(1)]) == Fraction(n - 1, n) for n in range(2, 9))
    ok &= n_ok
    lines.append(f"gini_monopoly_upper_bound_n2_to_8={n_ok}")

    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode()).hexdigest()[:16]
    print(payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL:", "ALL PASS" if ok else "FAIL")
    assert ok

if __name__ == "__main__":
    main()
