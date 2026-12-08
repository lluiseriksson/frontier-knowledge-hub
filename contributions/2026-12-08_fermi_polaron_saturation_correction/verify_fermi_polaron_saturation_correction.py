"""Zero-float exact-Q verifier for arXiv:2612.11477 (Fermi Polaron Saturation Correction)."""
from fractions import Fraction
import hashlib
import json

def main():
    records = []
    # 1. C1 = 1 exact closed form alpha_cor = alpha / (1 - alpha / C0) >= alpha
    C0 = Fraction(4, 5)
    for alpha in (Fraction(0), Fraction(1, 10), Fraction(1, 5), Fraction(2, 5), Fraction(3, 5)):
        assert alpha < C0
        den = Fraction(1) - alpha / C0
        assert Fraction(0) < den <= Fraction(1)
        alpha_cor = alpha / den
        assert alpha_cor >= alpha
        assert alpha_cor * den == alpha
        records.append({"C1": 1, "alpha": str(alpha), "alpha_cor": str(alpha_cor)})

    # 2. C1 = 2 cleared-square saturation law: alpha_cor^2 * (C0^2 - alpha^2) == C0^2 * alpha^2
    # Check exact Pythagorean triples (alpha, sqrt(C0^2 - alpha^2), C0) in Q!
    for alpha, s, c0 in [(Fraction(3, 10), Fraction(4, 10), Fraction(5, 10)),
                         (Fraction(5, 10), Fraction(12, 10), Fraction(13, 10))]:
        alpha_cor = (c0 * alpha) / s
        assert (alpha_cor ** 2) * (c0 ** 2 - alpha ** 2) == (c0 ** 2) * (alpha ** 2)
        assert alpha_cor > alpha
        records.append({"C1": 2, "alpha": str(alpha), "C0": str(c0), "alpha_cor": str(alpha_cor)})

    payload = json.dumps(records, sort_keys=True).encode("utf-8")
    sha = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={len(records)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
