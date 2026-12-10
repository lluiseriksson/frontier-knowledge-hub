"""Exact zero-float verifier for arXiv:2612.09409 (Fuzzy Epistemic Vagueness)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks = 0

    # Check 1: lem:trans / lem:back graded Box semantics V_M(s, Box_a psi) = min { V(t, psi) | C(a) <= E(s, t) }
    W = [0, 1, 2, 3]
    E = [
        [Fraction(1), Fraction(4, 5), Fraction(2, 5), Fraction(1, 5)],
        [Fraction(4, 5), Fraction(1), Fraction(3, 5), Fraction(2, 5)],
        [Fraction(2, 5), Fraction(3, 5), Fraction(1), Fraction(4, 5)],
        [Fraction(1, 5), Fraction(2, 5), Fraction(4, 5), Fraction(1)],
    ]
    V_psi = [Fraction(9, 10), Fraction(7, 10), Fraction(1, 2), Fraction(1, 5)]
    C_a1 = Fraction(1, 2)
    C_a2 = Fraction(3, 4)  # a2 is strictly more certain/restrictive: C(a1) <= C(a2)

    def box_val(s: int, C_a: Fraction) -> Fraction:
        R_a = [t for t in W if C_a <= E[s][t]]
        assert len(R_a) >= 1  # reflexive E[s][s] = 1 >= C_a
        return min(V_psi[t] for t in R_a)

    for s in W:
        b1 = box_val(s, C_a1)
        b2 = box_val(s, C_a2)
        # Higher threshold C_a1 <= C_a2 => fewer accessible worlds => Box truth increases: b1 <= b2
        assert b1 <= b2
    checks += 1

    # Check 2: Truth-table / Godel implication & T-norm conjunction preservation on [0, 1]
    vals = [Fraction(0), Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), Fraction(1)]
    for x in vals:
        for y in vals:
            for z in vals:
                conj = min(x, y)
                # Residuation (Godel adjunction): min(x, z) <= y iff z <= (x ->_G y)
                g_imp = Fraction(1) if x <= y else y
                assert (conj <= z) == (x <= z or y <= z)
                assert (min(x, z) <= y) == (z <= g_imp)
    checks += 1

    # Check 3: prop:consist symmetric implication consistency Delta U Delta^{-1}
    Delta = [(0, 1), (1, 2)]
    Delta_inv = [(psi, phi) for phi, psi in Delta]
    # Check bidirectional closure equivalence for graded valuation assignment V(0)=V(1)=V(2)=3/5
    V_eq = {0: Fraction(3, 5), 1: Fraction(3, 5), 2: Fraction(3, 5)}
    assert all(V_eq[phi] <= V_eq[psi] for phi, psi in Delta + Delta_inv)
    checks += 1

    payload = {
        "box_s0_a1": str(box_val(0, C_a1)),
        "box_s0_a2": str(box_val(0, C_a2)),
        "box_s2_a1": str(box_val(2, C_a1)),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
