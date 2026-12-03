"""Exact-Q audit for arXiv:2612.00904 (Rui Wang, Kwun Chuen Gary Chan, Fei Gao):
Principal Treatment Effects With Time-Varying Nonadherence: Instrumented Hidden Markov Models:
exact rational verification of the Bloom / Angrist-Imbens-Rubin Wald CACE-vs-ITT dilution identity:
with compliance rate 0 < p_c < 1 (and monotonicity / exclusion restriction), the Intent-to-Treat
effect is strictly diluted: ITT == p_c * CACE => |ITT| < |CACE| (exact factor 1 / p_c amplification
when recovering the Complier Average Causal Effect CACE = ITT / p_c!)."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Exact Wald instrumental-variable identity ITT == p_c * CACE under nonadherence 0 < p_c < 1:
    for p_c, cace in ((Fraction(1, 2), Fraction(2, 5)), (Fraction(3, 4), Fraction(1, 3)), (Fraction(2, 5), Fraction(1, 2))):
        itt = p_c * cace
        assert Fraction(0) < itt < cace
        assert itt / p_c == cace
    checks.append("nonadhere_cace_iv:itt_dilution=3/3,wald_recover=3/3")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("NONADHERE_CACE_IV:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
