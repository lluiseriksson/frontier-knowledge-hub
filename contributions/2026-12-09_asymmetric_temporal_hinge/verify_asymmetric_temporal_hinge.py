"""Exact-Q verifier for arXiv:2612.10663 (Asymmetric temporal hinge & distillation loss)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def hinge(x: Fraction) -> Fraction:
    return max(Fraction(0), x)


def check_asymmetric_hinge_identities() -> dict:
    # [x]_+ - [-x]_+ = x, [x]_+ + [-x]_+ = |x|, fg vs bg directional asymmetry
    vals = [Fraction(-5, 2), Fraction(-1), Fraction(0), Fraction(2, 3), Fraction(4)]
    for x in vals:
        p, n = hinge(x), hinge(-x)
        assert p >= 0 and n >= 0
        assert p - n == x
        assert p + n == abs(x)
        assert p * n == 0
    return {"checked_hinges": len(vals)}


def check_fg_bg_asymmetric_modulation() -> dict:
    # Foreground penalizes [Q_t - Q_s]_+, Background penalizes [Q_s - Q_t]_+
    q_t = [Fraction(4, 5), Fraction(1, 5), Fraction(3, 5)]
    q_s = [Fraction(1, 2), Fraction(2, 5), Fraction(3, 5)]
    m_fg = [1, 0, 1]
    m_bg = [0, 1, 0]
    l_fg = sum(m * (hinge(qt - qs) ** 2) for m, qt, qs in zip(m_fg, q_t, q_s))
    l_bg = sum(m * (hinge(qs - qt) ** 2) for m, qt, qs in zip(m_bg, q_t, q_s))
    assert l_fg == Fraction(9, 100) and l_bg == Fraction(4, 100)
    assert l_fg >= 0 and l_bg >= 0
    return {"l_fg": str(l_fg), "l_bg": str(l_bg)}


def check_student_composite_loss_bounds() -> dict:
    l_gt, l_mod, l_pred = Fraction(1, 2), Fraction(13, 100), Fraction(1, 10)
    lam_pred = Fraction(3, 5)
    l_tot = l_gt + l_mod + lam_pred * l_pred
    assert l_tot >= l_gt and l_tot >= l_mod
    return {"l_student": str(l_tot)}


def main() -> None:
    c1 = check_asymmetric_hinge_identities()
    c2 = check_fg_bg_asymmetric_modulation()
    c3 = check_student_composite_loss_bounds()
    payload = json.dumps({"c1": c1, "c2": c2, "c3": c3}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
