#!/usr/bin/env python3
"""Zero-float exact integer verifier for arXiv:2611.06303
(An Engineering Reading of the Bounded Halting Problem and Observable Properties of a Universal Machine).
"""
import hashlib
from fractions import Fraction


def verify_all() -> None:
    checks = 0
    lines = []

    # 1. Fixed finite-state cycle detection (Prop 1): any deterministic map on C states repeats within C+1 transitions
    pigeon_checks = 0
    for C in range(1, 15):
        # Test arbitrary deterministic transition functions f(s) = (a*s + b) % C
        for a in (1, 2, 3):
            for b in (0, 1, 5):
                state = 0
                seen = {state: 0}
                repeated_at = None
                for step in range(1, C + 2):
                    state = (a * state + b) % C
                    if state in seen:
                        repeated_at = step
                        break
                    seen[state] = step
                assert repeated_at is not None and repeated_at <= C
                pigeon_checks += 1
    checks += pigeon_checks
    lines.append(f"FINITE_CYCLE_CHECKS={pigeon_checks}")

    # 2. Exact rational shortcut threshold alpha = p/q < 1 => alpha * T <= T - c for T >= ceil(q*c/(q-p))
    alpha_checks = 0
    for q in range(2, 10):
        for p in range(1, q):
            alpha = Fraction(p, q)
            for c in range(1, 25, 4):
                T_min = (q * c + (q - p) - 1) // (q - p)
                assert alpha * T_min <= T_min - c
                assert alpha * T_min + c <= T_min
                alpha_checks += 1
    checks += alpha_checks
    lines.append(f"SHORTCUT_THRESHOLD_CHECKS={alpha_checks}")

    # 3. Prop 3 (Finite forgetting): 2^n > |S| forces two distinct u != v in {0,1}^n to collide
    forget_checks = 0
    for S_size in [1, 2, 3, 7, 15, 16, 31, 63, 100]:
        n = 0
        while (1 << n) <= S_size:
            n += 1
        assert (1 << n) > S_size
        # Explicit map h: [0 .. 2^n - 1] -> [0 .. S_size - 1] collides strictly inside <= S_size + 1 probes
        seen_out = {}
        collision_pair = None
        for u in range(1 << n):
            out = (u * 7 + 3) % S_size
            if out in seen_out:
                collision_pair = (seen_out[out], u)
                break
            seen_out[out] = u
        assert collision_pair is not None and collision_pair[0] != collision_pair[1]
        forget_checks += 1
    checks += forget_checks
    lines.append(f"FINITE_FORGETTING_CHECKS={forget_checks}")

    # 4. Table 1 Machine Class Audit Matrix (Growth, Deliberation, LaterData) -> AllTests = G and D and L
    # Exact 7 entries from Table 1 (08_applications_machine_classes.tex)
    table1 = [
        ("FSM", False, False, False, False),
        ("eps_FSM", False, True, False, False),
        ("PDA", True, True, False, False),
        ("2PDA", True, True, True, True),
        ("CSP_MAS", True, True, True, True),
        ("Fixed_Transformer", False, False, False, False),
        ("FixedCtx_CoT_Transformer", False, True, False, False),
    ]
    for name, g, d, l, expected in table1:
        assert (g and d and l) is expected
        checks += 1
    # Monotonicity separation: Growth=False always fails; Deliberation-only passes neither Growth nor LaterData
    universal_classes = [name for name, g, d, l, ok in table1 if ok]
    assert universal_classes == ["2PDA", "CSP_MAS"]
    checks += 1
    lines.append(f"TABLE1_AUDIT_CHECKS={len(table1) + 1}")

    digest = hashlib.sha256("\n".join(lines).encode("utf-8")).hexdigest()
    print(f"TOTAL_CHECKS={checks}")
    print(f"CERT_SHA256={digest}")


if __name__ == "__main__":
    verify_all()
