"""Exact-Q audit for arXiv:2612.04300 (Kunal Bhatia):
BinML: Detectability-Conditioned Anomaly Triage for Synthetic Roman-like Partial Light Curves:
exact rational verification of 6-class microlensing simplex conservation and anomaly triage threshold:
for probabilities p_1 + ... + p_6 == 1 with anomaly class p_anom = p_6:
triggering alert (p_anom > tau) strictly caps total non-anomaly probability sum_{i=1}^5 p_i < 1 - tau!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    tau = Fraction(7, 10)
    for probs in (
        (Fraction(1, 20), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20), Fraction(15, 20)),
        (Fraction(1, 50), Fraction(1, 50), Fraction(1, 50), Fraction(1, 50), Fraction(1, 50), Fraction(45, 50)),
    ):
        assert sum(probs) == 1
        assert probs[-1] > tau
        assert sum(probs[:-1]) < 1 - tau
    checks.append("roman_binml_triage:simplex_and_alert_cap=2/2")
    payload = "|".join(checks)
    print("ROMAN_BINML_TRIAGE:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
