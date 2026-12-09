"""Exact-Q verifier for arXiv:2612.10714 (CSI binary overlap & alignment bounds)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_csi_binary_decomposition() -> dict:
    # Verify CSI = (1 + sum (B_i - Bh_i)^2 / sum (B_i * Bh_i))^{-1} == TP / (TP + FP + FN)
    pairs = [
        ([1, 1, 0, 1, 0, 1], [1, 0, 1, 1, 0, 1]),
        ([1, 1, 1, 0, 0, 0, 1, 1], [1, 1, 0, 1, 0, 0, 1, 1]),
        ([1, 0, 1, 0], [1, 0, 1, 0]),
    ]
    csis = []
    for b, bh in pairs:
        tp = sum(x * y for x, y in zip(b, bh))
        sym_diff = sum((x - y) ** 2 for x, y in zip(b, bh))
        fp = sum((1 - x) * y for x, y in zip(b, bh))
        fn = sum(x * (1 - y) for x, y in zip(b, bh))
        assert sym_diff == fp + fn
        csi_eq = Fraction(1, 1) / (Fraction(1) + Fraction(sym_diff, tp))
        csi_tp = Fraction(tp, tp + fp + fn)
        assert csi_eq == csi_tp
        assert Fraction(0) <= csi_eq <= Fraction(1)
        csis.append(str(csi_eq))
    return {"csis": csis}


def check_intensity_wmae_monotonicity() -> dict:
    ys = [0, 4, 9, 16, 25]
    y_hats = [1, 5, 7, 16, 20]
    for beta in [Fraction(1, 4), Fraction(1, 2)]:
        ws = [1 + beta * int(y ** 0.5) for y in ys]
        assert all(ws[i] <= ws[i + 1] for i in range(len(ws) - 1))
        wmae = Fraction(sum(w * abs(y - yh) for w, y, yh in zip(ws, ys, y_hats)), len(ys))
        mae = Fraction(sum(abs(y - yh) for y, yh in zip(ys, y_hats)), len(ys))
        assert wmae >= mae
    return {"wmae_ge_mae": True}


def check_spatial_cosine_loss_nonneg() -> dict:
    # L_GS = 1 - <y, yh> / (||y|| ||yh|| + eps) -> by CS on squares, <y, yh>^2 <= ||y||^2 * ||yh||^2
    vecs = [
        ([2, 3, 1], [1, 4, 2]),
        ([5, 0, 2], [3, 1, 4]),
    ]
    for y, yh in vecs:
        dot = sum(a * b for a, b in zip(y, yh))
        ny2 = sum(a * a for a in y)
        nh2 = sum(b * b for b in yh)
        assert dot * dot <= ny2 * nh2
    return {"cs_checks": len(vecs)}


def main() -> None:
    c1 = check_csi_binary_decomposition()
    c2 = check_intensity_wmae_monotonicity()
    c3 = check_spatial_cosine_loss_nonneg()
    payload = json.dumps({"c1": c1, "c2": c2, "c3": c3}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
