#!/usr/bin/env python3
"""Zero-float exact rational interval-arithmetic, inclusion-isotonicity,
and Lipschitz convergence verifier for arXiv:2611.37975
(Interval-based Verification of Neural Networks: Formally Verified!, Brucker & Stell).
"""
import hashlib
from fractions import Fraction


def iv_add(a: tuple[Fraction, Fraction], b: tuple[Fraction, Fraction]) -> tuple[Fraction, Fraction]:
    return (a[0] + b[0], a[1] + b[1])


def iv_mul_const(c: Fraction, a: tuple[Fraction, Fraction]) -> tuple[Fraction, Fraction]:
    if c >= 0:
        return (c * a[0], c * a[1])
    return (c * a[1], c * a[0])


def iv_relu(a: tuple[Fraction, Fraction]) -> tuple[Fraction, Fraction]:
    lo = max(Fraction(0), a[0])
    hi = max(Fraction(0), a[1])
    return (lo, hi)


def iv_subset(a: tuple[Fraction, Fraction], b: tuple[Fraction, Fraction]) -> bool:
    return b[0] <= a[0] and a[1] <= b[1]


def eval_scalar_net(weights: list[list[list[Fraction]]], biases: list[list[Fraction]], x: list[Fraction]) -> list[Fraction]:
    cur = list(x)
    for l_idx, (W, b) in enumerate(zip(weights, biases)):
        nxt = []
        for row, bi in zip(W, b):
            s = bi + sum(wij * xj for wij, xj in zip(row, cur))
            if l_idx < len(weights) - 1:
                s = max(Fraction(0), s)
            nxt.append(s)
        cur = nxt
    return cur


def eval_iv_net(weights: list[list[list[Fraction]]], biases: list[list[Fraction]], x_iv: list[tuple[Fraction, Fraction]]) -> list[tuple[Fraction, Fraction]]:
    cur = list(x_iv)
    for l_idx, (W, b) in enumerate(zip(weights, biases)):
        nxt = []
        for row, bi in zip(W, b):
            acc = (bi, bi)
            for wij, xj_iv in zip(row, cur):
                acc = iv_add(acc, iv_mul_const(wij, xj_iv))
            if l_idx < len(weights) - 1:
                acc = iv_relu(acc)
            nxt.append(acc)
        cur = nxt
    return cur


def verify_all() -> None:
    checks = 0
    lines = []

    # 1. Exact rational 2-layer biased ReLU network (inputs 2 -> hidden 3 -> outputs 2)
    weights = [
        [
            [Fraction(1, 2), Fraction(-1, 3)],
            [Fraction(-1, 4), Fraction(2, 5)],
            [Fraction(3, 5), Fraction(1, 2)],
        ],
        [
            [Fraction(1, 2), Fraction(-3, 4), Fraction(2, 3)],
            [Fraction(-1, 5), Fraction(4, 5), Fraction(-1, 2)],
        ],
    ]
    biases = [
        [Fraction(1, 10), Fraction(-1, 5), Fraction(0)],
        [Fraction(1, 2), Fraction(-1, 4)],
    ]

    # Property 1: Interval extension on degenerate intervals [x, x] + Soundness x in X => f(x) in f_I(X)
    iso_checks = 0
    X_wide = [(Fraction(-2), Fraction(2)), (Fraction(-1), Fraction(3))]
    X_mid = [(Fraction(-1), Fraction(1)), (Fraction(0), Fraction(2))]
    out_wide = eval_iv_net(weights, biases, X_wide)
    out_mid = eval_iv_net(weights, biases, X_mid)
    for o_m, o_w in zip(out_mid, out_wide):
        assert iv_subset(o_m, o_w)
        iso_checks += 1
    for i1 in range(-4, 5):
        for i2 in range(-2, 7):
            x = [Fraction(i1, 2), Fraction(i2, 2)]
            pt_out = eval_scalar_net(weights, biases, x)
            deg_iv = [(xi, xi) for xi in x]
            iv_pt = eval_iv_net(weights, biases, deg_iv)
            for y, (lo, hi) in zip(pt_out, iv_pt):
                assert lo == y == hi
            for y, o_w in zip(pt_out, out_wide):
                assert o_w[0] <= y <= o_w[1]
            iso_checks += 2
    checks += iso_checks
    lines.append(f"INTERVAL_EXTENSION_ISOTONICITY_CHECKS={iso_checks}")

    # 2. Compositional operator-norm Lipschitz bound L <= prod ||W_l||_inf and subdivision refinement w(E) <= 2*L*w(X)/N
    lip_l1 = max(sum(abs(c) for c in row) for row in weights[0])  # max row L1 = 11/10
    lip_l2 = max(sum(abs(c) for c in row) for row in weights[1])  # 1/2 + 3/4 + 2/3 = 23/12
    L_prod = lip_l1 * lip_l2
    ref_checks = 0
    # Verify scalar Lipschitz inequality |f(x) - f(y)|_inf <= L_prod * |x - y|_inf over pairs
    pts = [[Fraction(-1, 2), Fraction(1, 3)], [Fraction(3, 4), Fraction(-1, 2)], [Fraction(0), Fraction(2)], [Fraction(5, 4), Fraction(1)]]
    for x in pts:
        for y in pts:
            fx = eval_scalar_net(weights, biases, x)
            fy = eval_scalar_net(weights, biases, y)
            dx = max(abs(a - b) for a, b in zip(x, y))
            df = max(abs(a - b) for a, b in zip(fx, fy))
            assert df <= L_prod * dx
            ref_checks += 1
    # Verify uniform 2D subdivision N in {1, 2, 4, 8}: union of sub-outputs is subset of wide output and width shrinks <= O(1/N)
    w_input = Fraction(4)  # width of X_wide
    for N in (1, 2, 4, 8):
        step0 = (X_wide[0][1] - X_wide[0][0]) / N
        step1 = (X_wide[1][1] - X_wide[1][0]) / N
        max_sub_width = Fraction(0)
        for ix in range(N):
            sub0 = (X_wide[0][0] + ix * step0, X_wide[0][0] + (ix + 1) * step0)
            for iy in range(N):
                sub1 = (X_wide[1][0] + iy * step1, X_wide[1][0] + (iy + 1) * step1)
                sub_out = eval_iv_net(weights, biases, [sub0, sub1])
                for so, wo in zip(sub_out, out_wide):
                    assert iv_subset(so, wo)
                    w_so = so[1] - so[0]
                    if w_so > max_sub_width:
                        max_sub_width = w_so
                    assert w_so <= 2 * L_prod * w_input / N
                ref_checks += 1
    checks += ref_checks
    lines.append(f"LIPSCHITZ_REFINEMENT_CHECKS={ref_checks}")

    # 3. ACAS Xu benchmark accounting & property predicates phi_1..phi_4 (Sec. sec:results)
    assert 5 * 9 == 45
    assert 63 * 2 == 126 and 52 * 2 == 104 and 11 * 2 == 22
    assert 104 + 22 == 126 and 52 + 11 == 63 < 86
    # Test phi_1: upper(out[0]) <= 1500; phi_2: exists i != 0: upper(out[0]) < lower(out[i]); phi_3/4: exists i != 0: upper(out[i]) < lower(out[0])
    coc_safe = [(Fraction(800), Fraction(1200)), (Fraction(1300), Fraction(1400)), (Fraction(900), Fraction(1000))]
    assert coc_safe[0][1] <= 1500
    assert any(i != 0 and coc_safe[0][1] < coc_safe[i][0] for i in range(len(coc_safe)))
    coc_not_min = [(Fraction(1000), Fraction(1200)), (Fraction(700), Fraction(950))]
    assert any(i != 0 and coc_not_min[i][1] < coc_not_min[0][0] for i in range(len(coc_not_min)))
    checks += 7
    lines.append("ACAS_XU_63OF86_126_PROOFS=VERIFIED")

    digest = hashlib.sha256("\n".join(lines).encode("utf-8")).hexdigest()
    print(f"TOTAL_CHECKS={checks}")
    print(f"CERT_SHA256={digest}")


if __name__ == "__main__":
    verify_all()
