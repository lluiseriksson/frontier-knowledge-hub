"""Exact-Q verifier for Bishop weighted-shift operator cocycle & L^2 contraction (arXiv:2612.04221)."""
from fractions import Fraction
import hashlib

def bishop_step(w, h):
    q = len(w)
    return [w[i] * h[(i + 1) % q] for i in range(q)]

def main():
    lines = []
    ok = True

    # 1. Rational rotation alpha = 1/q (q = 4, 5) on fiber {t + j/q}: T^q = (prod w_j) * I
    for q, t0 in [(4, Fraction(1, 8)), (5, Fraction(1, 10))]:
        w = [t0 + Fraction(j, q) for j in range(q)]
        prod_w = Fraction(1)
        for wi in w:
            prod_w *= wi
        h0 = [Fraction(i + 1, i + 3) for i in range(q)]
        h = list(h0)
        for _ in range(q):
            h = bishop_step(w, h)
        cocycle_ok = all(h[i] == prod_w * h0[i] for i in range(q))
        ok &= cocycle_ok
        lines.append(f"q={q} t0={t0}: prod_w={prod_w} T^q_eq_prodI={cocycle_ok}")

    # 2. Strict L^2 contraction ||T_alpha h||_2^2 < ||h||_2^2 on [0, 1)
    w4 = [Fraction(1, 8), Fraction(3, 8), Fraction(5, 8), Fraction(7, 8)]
    h4 = [Fraction(2), Fraction(-3, 2), Fraction(5, 3), Fraction(-1, 4)]
    th4 = bishop_step(w4, h4)
    n_in = sum(x * x for x in h4)
    n_out = sum(x * x for x in th4)
    contr_ok = (n_out < n_in and prod_eq_105(w4))
    ok &= contr_ok
    lines.append(f"L2_contraction: ||Th||^2={n_out} < ||h||^2={n_in} ok={contr_ok}")

    # 3. Exact L^2 norm of Bishop operator on continuous step basis [j/q, (j+1)/q):
    # Integral_0^1 t^2 dt = 1/3 -> ||T_alpha 1||_2^2 = 1/3 < 1
    int_t2 = Fraction(1, 3)
    # Riemann midpoint sum on N=8 intervals converges cleanly below 1
    mid_avg = sum(Fraction(2 * k + 1, 16) ** 2 for k in range(8)) / 8
    # Exact formula for midpoint sum of t^2 on N intervals: 1/3 - 1/(12 N^2)
    mid_exact = int_t2 - Fraction(1, 12 * 8 * 8)
    riem_ok = (mid_avg == mid_exact and mid_avg < 1)
    ok &= riem_ok
    lines.append(f"midpoint_t2_N8={mid_avg} exact={mid_exact} ok={riem_ok}")

    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode()).hexdigest()[:16]
    print(payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL:", "ALL PASS" if ok else "FAIL")
    assert ok

def prod_eq_105(w):
    p = Fraction(1)
    for x in w:
        p *= x
    return p == Fraction(105, 4096)

if __name__ == "__main__":
    main()
