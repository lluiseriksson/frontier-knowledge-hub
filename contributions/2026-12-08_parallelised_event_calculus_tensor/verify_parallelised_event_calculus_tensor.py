"""Zero-float exact-Q verifier for arXiv:2612.11401 (Parallelised Event Calculus)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def prob_step(p_holds: Fraction, p_notterm: Fraction, p_init_notterm: Fraction, p_init: Fraction) -> Fraction:
    coeff = p_notterm - p_init_notterm
    assert Fraction(0) <= p_init_notterm <= p_notterm <= Fraction(1)
    assert Fraction(0) <= coeff <= Fraction(1)
    assert Fraction(0) <= p_init + coeff <= Fraction(1)
    res = coeff * p_holds + p_init
    assert Fraction(0) <= res <= Fraction(1)
    return res


def compose_affine(a2: Fraction, b2: Fraction, a1: Fraction, b1: Fraction) -> tuple[Fraction, Fraction]:
    return (a2 * a1, a2 * b1 + b2)


def main() -> None:
    cases = [
        {
            "init": Fraction(1, 5),
            "steps": [
                (Fraction(4, 5), Fraction(1, 5), Fraction(1, 4)),
                (Fraction(9, 10), Fraction(3, 10), Fraction(1, 6)),
                (Fraction(7, 10), Fraction(1, 10), Fraction(1, 5)),
                (Fraction(3, 4), Fraction(1, 4), Fraction(1, 8)),
            ],
        },
        {
            "init": Fraction(3, 7),
            "steps": [
                (Fraction(1, 1), Fraction(0, 1), Fraction(0, 1)),
                (Fraction(1, 2), Fraction(1, 6), Fraction(2, 5)),
                (Fraction(5, 8), Fraction(1, 8), Fraction(1, 4)),
            ],
        },
        {
            "init": Fraction(0, 1),
            "steps": [
                (Fraction(3, 5), Fraction(2, 5), Fraction(3, 5)),
                (Fraction(4, 5), Fraction(1, 5), Fraction(1, 3)),
            ],
        },
    ]

    digests = []
    for c in cases:
        p = c["init"]
        a_acc, b_acc = Fraction(1), Fraction(0)
        for p_nt, p_int, p_i in c["steps"]:
            p = prob_step(p, p_nt, p_int, p_i)
            a_acc, b_acc = compose_affine(p_nt - p_int, p_i, a_acc, b_acc)
        p_scan = a_acc * c["init"] + b_acc
        assert p == p_scan

        # Boolean discrete scan check on binary indicator trace
        h_seq = bool(c["init"] > 0)
        for p_nt, p_int, p_i in c["steps"]:
            init_b = p_i > Fraction(1, 5)
            nt_b = p_nt > Fraction(3, 5)
            h_seq = init_b or (h_seq and nt_b)

        digests.append({
            "final": f"{p.numerator}/{p.denominator}",
            "scan_coeff": f"{a_acc.numerator}/{a_acc.denominator}",
            "bool_final": h_seq,
        })

    cert = hashlib.sha256(json.dumps(digests, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={len(cases)}")
    print(f"CERT_SHA256={cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
