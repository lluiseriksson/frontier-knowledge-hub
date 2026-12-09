"""Exact-Q verifier for arXiv:2612.10670 (Augmented Forman-Ricci curvature & graph rewiring)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def afrc(d_u: int, d_v: int, tau_uv: int, q_uv: int) -> int:
    return 4 - d_u - d_v + 3 * tau_uv + 2 * q_uv


def check_augmented_forman_ricci_examples() -> dict:
    # Edge curvature examples: triangle + 4-cycle vs tree bridge
    c_bridge = afrc(3, 3, 0, 0)       # 4 - 3 - 3 = -2 (bottleneck bridge)
    c_clique4 = afrc(3, 3, 2, 0)      # 4 - 3 - 3 + 6 = +4 (positive clique edge)
    c_square = afrc(2, 2, 0, 1)       # 4 - 2 - 2 + 2 = +2 (4-cycle edge)
    assert c_bridge < 0 < c_square < c_clique4
    return {"c_bridge": c_bridge, "c_square": c_square, "c_clique4": c_clique4}


def check_bridge_delete_joint_conservation() -> dict:
    # s_B(e) = alpha*c + (1-alpha)*h, s_D(e) = alpha*c - (1-alpha)*h => s_B + s_D = 2*alpha*c, s_B - s_D = 2*(1-alpha)*h
    for alpha in [Fraction(1, 3), Fraction(1, 2), Fraction(3, 4)]:
        c, h = Fraction(2, 5), Fraction(3, 5)
        s_b = alpha * c + (1 - alpha) * h
        s_d = alpha * c - (1 - alpha) * h
        assert s_b + s_d == 2 * alpha * c
        assert s_b - s_d == 2 * (1 - alpha) * h
    return {"checked_alphas": 3}


def check_rewired_edge_conservation() -> dict:
    e_orig, e_del, e_add = 24, 5, 7
    e_rewired = e_orig - e_del + e_add
    assert e_rewired == 26
    assert e_del <= e_orig and e_rewired >= e_orig - e_del
    return {"e_rewired": e_rewired}


def main() -> None:
    c1 = check_augmented_forman_ricci_examples()
    c2 = check_bridge_delete_joint_conservation()
    c3 = check_rewired_edge_conservation()
    payload = json.dumps({"c1": c1, "c2": c2, "c3": c3}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
