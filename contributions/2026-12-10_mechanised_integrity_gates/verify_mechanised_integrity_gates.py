"""Exact zero-float verifier for arXiv:2612.08443 (Mechanised Integrity Gates for Machine-Generated Papers)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def round_half_width(d: int) -> Fraction:
    return Fraction(1, 2) * (Fraction(1, 10) ** d)


def match_rule(val_x: Fraction, tau: str, v_k: Fraction, d: int) -> bool:
    if tau == "int":
        return val_x == v_k and d == 0
    return abs(val_x - v_k) <= round_half_width(d)


def untraced_count(manuscript_nums: list[tuple[str, Fraction, int, Fraction]], latex_err: bool) -> tuple[int, bool]:
    untraced = sum(0 if match_rule(vx, tau, vk, d) else 1 for tau, vx, d, vk in manuscript_nums)
    blocks = (untraced > 0) or latex_err
    return untraced, blocks


def main() -> None:
    checks_passed = 0

    # Check 1: Clean manuscript verification Match(x_j, v_k) => untraced=0, blocks=False (eq:match_rule, eq:block_rule)
    ledger_items = [
        ("int", Fraction(128385), 0, Fraction(128385)),
        ("dec", Fraction(875, 1000), 3, Fraction(875, 1000)),
        ("dec", Fraction(314, 100), 2, Fraction(314159, 100000)),  # |3.14 - 3.14159| = 0.00159 <= 0.005
    ]
    u0, b0 = untraced_count(ledger_items, latex_err=False)
    assert u0 == 0 and b0 is False
    checks_passed += 1

    # Check 2: Zero false-alarm soundness on meaning-preserving edit (prop:soundness)
    # Reordering sentences / changing display precision cleanly within half-width keeps untraced == 0 and blocks == False
    edited_items = [ledger_items[2], ledger_items[0], ledger_items[1]]
    u_ed, b_ed = untraced_count(edited_items, latex_err=False)
    assert u_ed == 0 and b_ed is False
    checks_passed += 1

    # Check 3: Completeness against single-site numeric perturbation (prop:completeness)
    # Perturb integer literal 128385 -> 128386 OR perturb 3.14 -> 3.16 (|3.16 - 3.14159| > 0.005)
    pert_int = [("int", Fraction(128386), 0, Fraction(128385)), ledger_items[1], ledger_items[2]]
    u_pi, b_pi = untraced_count(pert_int, latex_err=False)
    pert_dec = [ledger_items[0], ledger_items[1], ("dec", Fraction(316, 100), 2, Fraction(314159, 100000))]
    u_pd, b_pd = untraced_count(pert_dec, latex_err=False)
    assert u_pi == 1 and b_pi is True
    assert u_pd == 1 and b_pd is True
    checks_passed += 1

    cert = {
        "arxiv": "2612.08443",
        "clean_untraced": u0,
        "soundness_untraced": u_ed,
        "pert_int_untraced": u_pi,
        "pert_dec_untraced": u_pd,
        "checks": checks_passed,
    }
    digest = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
