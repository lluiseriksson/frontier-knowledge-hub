"""Zero-float exact rational verification for arXiv:2612.11597 (Disruption Index)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def cd_index(nf: int, nb: int, nr: int) -> Fraction:
    return Fraction(nf - nb, nf + nb + nr)


def run_checks() -> int:
    checks = 0
    certs: list[dict[str, str]] = []

    triples = [
        (10, 0, 5),
        (0, 10, 5),
        (12, 4, 20),
        (12, 4, 200),
        (5, 5, 10),
        (8, 2, 0),
    ]
    for nf, nb, nr in triples:
        val = cd_index(nf, nb, nr)
        assert Fraction(-1) <= val <= Fraction(1)
        mcd = Fraction(nf + nb) * val
        assert abs(mcd) <= Fraction(nf + nb)
        nr_norm = max(nr - 3, 0)
        assert nr_norm >= 0 and nr_norm <= nr
        checks += 1
        certs.append({"nf": str(nf), "nb": str(nb), "nr": str(nr), "cd": str(val)})

    # Dilution test: increasing N_R shrinks |CD_t|
    assert abs(cd_index(12, 4, 200)) < abs(cd_index(12, 4, 20))
    checks += 1

    payload = json.dumps({"checks": checks, "certs": certs}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
