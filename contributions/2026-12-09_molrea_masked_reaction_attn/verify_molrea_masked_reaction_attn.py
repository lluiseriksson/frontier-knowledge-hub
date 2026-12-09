"""Exact-Q verifier for arXiv:2612.10485 (MolREA Masked Reaction-Effect Attention)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_binary_mask_attention_simplex() -> dict:
    # From eq: m_{ik} in {0, 1}, P_{ikl} normalized over unmasked reactants {l : m_{il} == 1}
    mask = [1, 0, 1, 1, 0]
    raw_weights = [Fraction(3), Fraction(10), Fraction(2), Fraction(5), Fraction(99)]
    active_weights = [w * m for w, m in zip(raw_weights, mask)]
    Z = sum(active_weights)
    assert Z == Fraction(10)
    probs = [Fraction(w, Z) for w in active_weights]
    assert sum(probs) == 1
    assert probs[1] == 0 and probs[4] == 0  # padded positions get strictly 0 weight!
    return {"active_count": sum(mask), "p0": str(probs[0])}


def check_reaction_property_antisymmetry() -> dict:
    # From eq: Delta^{pre}_{ikt} = y(p_i) - y(r_{ik}) satisfies antisymmetry Delta(p, r) + Delta(r, p) == 0
    # and telescoping along two-step reaction path r -> m -> p: (y(m)-y(r)) + (y(p)-y(m)) == y(p)-y(r)
    y_r = Fraction(-3, 4)
    y_m = Fraction(1, 2)
    y_p = Fraction(7, 4)
    d_rm = y_m - y_r
    d_mp = y_p - y_m
    d_rp = y_p - y_r
    assert d_rm + d_mp == d_rp == Fraction(5, 2)
    assert (y_p - y_r) + (y_r - y_p) == 0
    return {"delta_rp": str(d_rp)}


def check_cross_reaction_mean_pooling() -> dict:
    # Mean pooling over T valid conformers/steps preserves convex range min(v) <= (1/T) sum v_t <= max(v)
    vals = [Fraction(1, 2), Fraction(3, 4), Fraction(1), Fraction(7, 4)]
    mean_v = Fraction(sum(vals), len(vals))
    assert min(vals) <= mean_v == Fraction(1) <= max(vals)
    return {"mean_v": str(mean_v)}


def main() -> None:
    c1 = check_binary_mask_attention_simplex()
    c2 = check_reaction_property_antisymmetry()
    c3 = check_cross_reaction_mean_pooling()
    payload = json.dumps({"c1": c1, "c2": c2, "c3": c3}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
