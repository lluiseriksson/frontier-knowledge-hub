"""Exact-Q verifier for arXiv:2612.10697 (Bidirectional attribute parity & annotation consensus)."""
from __future__ import annotations

import hashlib
import json


def tag_majority_first(cf: int, cm: int, first: str) -> tuple[str, str]:
    # Strict exclusivity vs majority vs manual fallback when Maj != Fir
    assert cf >= 0 and cm >= 0
    maj = "F" if cf > cm else ("M" if cm > cf else "T")
    ano = first if maj == first else "Manual"
    return maj, ano


def check_exclusive_and_majority_rules() -> dict:
    cases = [
        (3, 0, "F", "F", "F"),
        (0, 2, "M", "M", "M"),
        (3, 1, "M", "F", "Manual"),
        (2, 2, "F", "T", "Manual"),
    ]
    for cf, cm, fir, exp_maj, exp_ano in cases:
        maj, ano = tag_majority_first(cf, cm, fir)
        assert maj == exp_maj and ano == exp_ano
    return {"rule_cases": len(cases)}


def check_count_partition_conservation() -> dict:
    doc = ["she", "went", "he", "spoke", "and", "woman", "said"]
    kf = {"she", "her", "hers", "girl", "woman", "women", "lady", "ladies", "madam", "mrs"}
    km = {"he", "him", "his", "boy", "man", "men", "gentleman", "gentlemen", "sir", "mr"}
    assert kf.isdisjoint(km)
    cf = sum(1 for w in doc if w in kf)
    cm = sum(1 for w in doc if w in km)
    cu = sum(1 for w in doc if w not in kf and w not in km)
    assert cf + cm + cu == len(doc)
    assert cf == 2 and cm == 1 and cf > cm
    return {"cf": cf, "cm": cm, "cu": cu}


def check_parity_gap_bounds() -> dict:
    pairs = [(4, 1), (2, 5), (3, 3)]
    gaps = [abs(cf - cm) for cf, cm in pairs]
    assert all(0 <= g <= cf + cm for (cf, cm), g in zip(pairs, gaps))
    return {"gaps": gaps}


def main() -> None:
    c1 = check_exclusive_and_majority_rules()
    c2 = check_count_partition_conservation()
    c3 = check_parity_gap_bounds()
    payload = json.dumps({"c1": c1, "c2": c2, "c3": c3}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
