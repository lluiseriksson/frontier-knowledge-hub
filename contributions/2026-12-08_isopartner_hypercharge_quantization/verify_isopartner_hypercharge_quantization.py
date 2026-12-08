"""Zero-float exact-Q verifier for arXiv:2612.11475 (Isopartner Electric & Dark Charge Quantization)."""
from fractions import Fraction
import hashlib
import json

def main():
    records = []
    states = [
        ("SM_left_lepton_nu", Fraction(1, 2), Fraction(0), Fraction(-1, 2), Fraction(0), Fraction(0), Fraction(0)),
        ("SM_left_lepton_e", Fraction(-1, 2), Fraction(0), Fraction(-1, 2), Fraction(0), Fraction(-1), Fraction(0)),
        ("SM_left_quark_u", Fraction(1, 2), Fraction(0), Fraction(1, 6), Fraction(0), Fraction(2, 3), Fraction(0)),
        ("SM_left_quark_d", Fraction(-1, 2), Fraction(0), Fraction(1, 6), Fraction(0), Fraction(-1, 3), Fraction(0)),
        ("DM_doublet_top", Fraction(0), Fraction(1, 2), Fraction(0), Fraction(-1, 2), Fraction(1, 2), Fraction(0)),
        ("DM_neutral", Fraction(0), Fraction(1, 2), Fraction(-1, 2), Fraction(-1, 2), Fraction(0), Fraction(0)),
    ]
    for name, t3l, t3h, x, m, q_exp, d_exp in states:
        q = t3l + t3h + x
        d = t3h + m
        assert q == q_exp and d == d_exp and q - d == t3l + x - m
        records.append({"state": name, "Q": str(q), "D": str(d)})

    payload = json.dumps(records, sort_keys=True).encode("utf-8")
    sha = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={len(records)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
